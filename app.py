"""
AgriMart Pakistan — Integrated Agricultural Inputs & Equipment Portal
Framework  : Streamlit
Architecture: 9-Step Modular GUI Pipeline (adapted from Artisan & Forge project)
Features   : AI Chatbot · Full Inventory · Stock Alerts · Predictive Restock
             Invoice Generator · Admin Analytics
No API key required — works fully offline.
"""

# ──────────────────────────────────────────────────────────────────────────────
# STEP 1: IMPORTS & PAGE CONFIG
# ──────────────────────────────────────────────────────────────────────────────
import streamlit as st
import pandas as pd
import urllib.parse

from chatbot   import answer_customer
from analytics import metrics, total_revenue, inventory_dataframe
from config    import WHATSAPP, SHOP_NAME

st.set_page_config(
    page_title=SHOP_NAME,
    page_icon="🌾",
    layout="wide"
)


# ──────────────────────────────────────────────────────────────────────────────
# STEP 2: INVENTORY DATA  (cached)
# ──────────────────────────────────────────────────────────────────────────────
@st.cache_data
def load_inventory() -> pd.DataFrame:
    return inventory_dataframe()


# ──────────────────────────────────────────────────────────────────────────────
# STEP 3: FEATURE — FULL INVENTORY CATALOG
# ──────────────────────────────────────────────────────────────────────────────
def show_inventory(df: pd.DataFrame):
    st.subheader("📋 Complete Product & Input Catalog")
    st.write("Browse, filter, and audit the entire AgriMart stock catalog.")

    col1, col2 = st.columns([2, 1])
    with col1:
        search = st.text_input("🔍 Search by name or category", "").strip().lower()
    with col2:
        categories = ["All"] + sorted(df["Category"].unique().tolist())
        selected_cat = st.selectbox("Filter by Category", categories)

    filtered = df.copy()
    if search:
        filtered = filtered[
            filtered["Item Name"].str.lower().str.contains(search) |
            filtered["Category"].str.lower().str.contains(search)
        ]
    if selected_cat != "All":
        filtered = filtered[filtered["Category"] == selected_cat]

    st.dataframe(
        filtered[["Item Name", "Category", "Gauge / Spec", "Rate (PKR)", "Availability"]],
        column_config={
            "Item Name":    "Product / Input",
            "Category":     "Category",
            "Gauge / Spec": "Specification",
            "Rate (PKR)":   st.column_config.NumberColumn("Rate (PKR)", format="PKR %d"),
            "Availability": "Status",
        },
        use_container_width=True,
        hide_index=True
    )


# ──────────────────────────────────────────────────────────────────────────────
# STEP 4: FEATURE — STOCK / OUT-OF-STOCK ALERTS
# ──────────────────────────────────────────────────────────────────────────────
def show_stock_alerts(df: pd.DataFrame):
    st.subheader("🚨 Critical Stock Alerts")
    st.write("Items marked **Made to Order** have zero stock and require attention.")

    out_df = df[df["Stock Quantity"] == 0]

    if out_df.empty:
        st.success("🎉 All items are currently in stock.")
    else:
        st.warning(f"⚠ {len(out_df)} item(s) are currently out of stock / made-to-order.")
        st.table(out_df[["Item Name", "Category", "Availability"]].reset_index(drop=True))


# ──────────────────────────────────────────────────────────────────────────────
# STEP 5: FEATURE — PREDICTIVE RESTOCK PLANNING
# ──────────────────────────────────────────────────────────────────────────────
def show_restock(df: pd.DataFrame):
    st.subheader("🔮 Predictive Restock Planning")
    st.write("Items whose stock quantity is at or below the minimum safety threshold.")

    low_df = df[df["Stock Quantity"] <= df["Min. Stock Level"]].copy()

    if low_df.empty:
        st.success("🟢 All stock levels are above the safety threshold.")
    else:
        low_df["Suggested Order Qty"] = (
            low_df["Min. Stock Level"] * 2 - low_df["Stock Quantity"]
        )
        st.dataframe(
            low_df[["Item Name", "Category", "Stock Quantity",
                    "Min. Stock Level", "Suggested Order Qty"]],
            column_config={
                "Stock Quantity":    "Current Units",
                "Min. Stock Level":  "Safety Threshold",
                "Suggested Order Qty": st.column_config.NumberColumn(
                    "Suggested Restock", format="+%d units"
                ),
            },
            use_container_width=True,
            hide_index=True
        )


# ──────────────────────────────────────────────────────────────────────────────
# STEP 6: FEATURE — INVOICE / QUOTATION GENERATOR
# ──────────────────────────────────────────────────────────────────────────────
def show_invoice(df: pd.DataFrame):
    st.subheader("🧾 Quick Rate Detection & Invoice Generator")

    available_df = df[df["Stock Quantity"] > 0]

    col1, col2 = st.columns([2, 1])

    with col1:
        st.markdown("##### 🛒 Add Items to Quote")

        selected_item = st.selectbox(
            "Choose product / input from catalog:",
            available_df["Item Name"].unique()
        )

        row = available_df[available_df["Item Name"] == selected_item].iloc[0]
        unit_rate = int(row["Rate (PKR)"])
        gauge     = row["Gauge / Spec"]
        max_qty   = int(row["Stock Quantity"])

        st.info(
            f"**Rate:** PKR {unit_rate:,}  |  "
            f"**Spec:** {gauge}  |  "
            f"**Max Available:** {max_qty} units"
        )

        qty = st.number_input(
            "Quantity:", min_value=1, max_value=max_qty, value=1, step=1
        )

        if "cart" not in st.session_state:
            st.session_state.cart = []

        if st.button("➕ Add to Invoice"):
            existing = next(
                (i for i in st.session_state.cart if i["name"] == selected_item), None
            )
            if existing:
                new_qty = min(existing["qty"] + qty, max_qty)
                existing["qty"]   = new_qty
                existing["total"] = new_qty * unit_rate
            else:
                st.session_state.cart.append({
                    "name":  selected_item,
                    "rate":  unit_rate,
                    "qty":   qty,
                    "total": unit_rate * qty,
                })
            st.toast(f"Added {selected_item} to invoice ✅")

    with col2:
        st.markdown("##### 💳 Current Invoice")
        if not st.session_state.cart:
            st.write("*Invoice is empty.*")
        else:
            cart_df    = pd.DataFrame(st.session_state.cart)
            grand_total = cart_df["total"].sum()
            st.dataframe(
                cart_df[["name", "rate", "qty", "total"]],
                column_config={
                    "name":  "Item",
                    "rate":  st.column_config.NumberColumn("Rate", format="PKR %d"),
                    "qty":   "Qty",
                    "total": st.column_config.NumberColumn("Total", format="PKR %d"),
                },
                hide_index=True,
                use_container_width=True
            )
            st.markdown(f"### **Grand Total: PKR {grand_total:,}**")

            if st.button("🗑 Clear Invoice"):
                st.session_state.cart = []
                st.rerun()


# ──────────────────────────────────────────────────────────────────────────────
# STEP 7: FEATURE — ADMIN ANALYTICS
# ──────────────────────────────────────────────────────────────────────────────
def show_analytics(df: pd.DataFrame):
    st.subheader("📊 Admin Analytics Dashboard")

    rev = total_revenue()
    col1, col2, col3 = st.columns(3)
    col1.metric("Total Catalog Value",   f"PKR {rev:,}")
    col2.metric("Total SKUs Tracked",    len(df))
    col3.metric("Out-of-Stock Items",    len(df[df["Stock Quantity"] == 0]))

    st.markdown("#### Category-wise Catalog Value (PKR)")
    dept_df = metrics()
    if not dept_df.empty:
        st.bar_chart(dept_df.set_index("Department")["Sales"])
    else:
        st.warning("No analytics data available.")

    st.markdown("#### Availability Breakdown")
    avail_counts = df["Availability"].value_counts().reset_index()
    avail_counts.columns = ["Status", "Count"]
    st.dataframe(avail_counts, hide_index=True, use_container_width=True)


# ──────────────────────────────────────────────────────────────────────────────
# STEP 8: WHATSAPP BUTTON HELPER
# ──────────────────────────────────────────────────────────────────────────────
def whatsapp_button():
    msg = urllib.parse.quote(
        "Hello! I need information about your seeds, fertilizers, or farm equipment."
    )
    st.link_button(
        "💬 WhatsApp The Owner",
        f"https://wa.me/{WHATSAPP}?text={msg}"
    )


# ──────────────────────────────────────────────────────────────────────────────
# STEP 9: MAIN APP — ROUTING & LAYOUT
# ──────────────────────────────────────────────────────────────────────────────
def main():
    inventory_df = load_inventory()

    # ── SIDEBAR ──────────────────────────────────────────────────────────────
    st.sidebar.title(f"🌾 {SHOP_NAME}")
    st.sidebar.markdown("---")
    st.sidebar.markdown("##### 📊 Live Metrics")
    st.sidebar.metric("Total SKUs",        len(inventory_df))
    st.sidebar.metric("Out-of-Stock",      len(inventory_df[inventory_df["Stock Quantity"] == 0]))
    st.sidebar.metric("Categories",        inventory_df["Category"].nunique())
    st.sidebar.markdown("---")
    st.sidebar.success("🟢 Mode: Offline — No API Key")
    st.sidebar.info("🤖 Engine: Keyword + Cosine Similarity")
    st.sidebar.markdown("---")
    whatsapp_button()

    # ── HEADER ───────────────────────────────────────────────────────────────
    st.title(f"🌾 {SHOP_NAME}")
    st.write(
        "Welcome to AgriMart Pakistan — your one-stop shop for "
        "**certified seeds, fertilizers, pesticides, farm machinery, irrigation "
        "equipment, soil tools, harvesting tools, storage solutions, animal feed, "
        "and farm safety gear**."
    )

    # ── TABS ─────────────────────────────────────────────────────────────────
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "💬 Farmer Chat",
        "📋 Full Inventory",
        "🚨 Stock Alerts",
        "🔮 Restock Planning",
        "🧾 Invoice & Rates",
        "📊 Admin Analytics",
    ])

    # TAB 1 — CHATBOT
    with tab1:
        st.subheader("💬 Farmer Chat Assistant")
        st.write(
            "Ask anything about our seeds, fertilizers, pesticides, machinery, "
            "irrigation equipment, or prices. "
            "No internet required — powered by keyword + cosine similarity matching."
        )

        if "chat_history" not in st.session_state:
            st.session_state.chat_history = []

        for msg in st.session_state.chat_history:
            with st.chat_message(msg["role"]):
                st.markdown(msg["content"])

        if user_q := st.chat_input(
            "Ask e.g.: 'What is the price of urea?' or 'Do you have a tractor?'"
        ):
            with st.chat_message("user"):
                st.markdown(user_q)
            st.session_state.chat_history.append({"role": "user", "content": user_q})

            reply = answer_customer(user_q)

            with st.chat_message("assistant"):
                st.markdown(reply)
            st.session_state.chat_history.append({"role": "assistant", "content": reply})

        st.markdown("---")
        whatsapp_button()

    # TAB 2 — INVENTORY
    with tab2:
        show_inventory(inventory_df)

    # TAB 3 — STOCK ALERTS
    with tab3:
        show_stock_alerts(inventory_df)

    # TAB 4 — RESTOCK PLANNING
    with tab4:
        show_restock(inventory_df)

    # TAB 5 — INVOICE
    with tab5:
        show_invoice(inventory_df)

    # TAB 6 — ADMIN ANALYTICS
    with tab6:
        show_analytics(inventory_df)


if __name__ == "__main__":
    main()
