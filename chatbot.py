"""
Rule-based chatbot engine for AgriMart Pakistan.
Uses cosine similarity over a 200-entry FAQ dataset — no API or internet required.
"""

import math
import re
from collections import Counter
from catalog import PRODUCT_CATALOG


# ──────────────────────────────────────────────────────────────────────────────
# TEXT UTILITIES
# ──────────────────────────────────────────────────────────────────────────────

def clean_text(text: str) -> list:
    """Lowercase, strip punctuation, split into tokens."""
    text = text.lower().strip()
    text = re.sub(r'[^\w\s]', '', text)
    return text.split()


def cosine_similarity(vec1: dict, vec2: dict) -> float:
    """Token-frequency cosine similarity between two Counter dicts."""
    intersection = set(vec1.keys()) & set(vec2.keys())
    dot = sum(vec1[t] * vec2[t] for t in intersection)
    mag1 = math.sqrt(sum(v ** 2 for v in vec1.values()))
    mag2 = math.sqrt(sum(v ** 2 for v in vec2.values()))
    if not mag1 or not mag2:
        return 0.0
    return dot / (mag1 * mag2)


# ──────────────────────────────────────────────────────────────────────────────
# FAQ DATASET  (200 entries — 5 intents × 40 products)
# ──────────────────────────────────────────────────────────────────────────────

def build_faq_dataset() -> list:
    """
    Programmatically generates 200 question-answer pairs using an
    Intent × Product matrix across the AgriMart product range.
    """
    intents = [
        {
            "q": "Do you have {} in stock?",
            "a": ("Yes! We carry {} at AgriMart Pakistan. "
                  "Check the Inventory tab for live stock status, "
                  "or contact us on WhatsApp at +92 300 1234567 for a quick confirmation.")
        },
        {
            "q": "What is the price of {}?",
            "a": ("The price for {} is listed in our Inventory & Rates tab. "
                  "All prices are set by the owner and reflect current market rates. "
                  "Contact us on WhatsApp for a bulk-order quote.")
        },
        {
            "q": "Can you deliver {} to my farm?",
            "a": ("Absolutely! We deliver {} directly to your farm or village. "
                  "Send your location to +92 300 1234567 on WhatsApp and we will "
                  "confirm delivery charges and timing within a few hours.")
        },
        {
            "q": "What brand or grade is your {}?",
            "a": ("Our {} is sourced from certified suppliers and available in multiple "
                  "grades. Check the Inventory tab for full specifications, or ask us on "
                  "WhatsApp at +92 300 1234567 for a recommendation based on your crop.")
        },
        {
            "q": "How long does it take to get {}?",
            "a": ("Delivery time for {} depends on stock and location. "
                  "Standard items are ready in 1–3 working days; "
                  "made-to-order machinery typically takes 2–4 weeks. "
                  "Contact us on WhatsApp at +92 300 1234567 to confirm your timeline.")
        },
    ]

    # 40 distinct product names pulled from the catalog
    product_names = [p["name"] for p in PRODUCT_CATALOG]
    # Pad to exactly 40 if catalog has fewer entries (shouldn't happen)
    while len(product_names) < 40:
        product_names.append("Agricultural Product")
    product_names = product_names[:40]

    faq = []
    for intent in intents:
        for pname in product_names:
            faq.append({
                "question": intent["q"].format(pname),
                "answer":   intent["a"].format(pname),
            })

    return faq  # 5 × 40 = 200 entries


# ──────────────────────────────────────────────────────────────────────────────
# STATIC KNOWLEDGE BASE  (keyword-based quick answers)
# ──────────────────────────────────────────────────────────────────────────────

_CATALOG_LIST = "\n".join(
    f"• {p['name']} ({p['category']}) — PKR {p['price']:,}  [{p['availability']}]"
    for p in PRODUCT_CATALOG
)

KNOWLEDGE = [
    {
        "keywords": ["seed", "seeds", "wheat seed", "rice seed", "maize seed", "cotton seed", "hybrid"],
        "answer": (
            "We stock high-quality certified seeds:\n"
            "• Hybrid Wheat Seed (Premium) — PKR 6,500/40kg\n"
            "• Basmati Rice Seed (Super) — PKR 8,200/20kg\n"
            "• Hybrid Maize Seed — PKR 9,800/10kg\n"
            "• Cotton Seed (BT Variety) — PKR 12,500/5kg\n"
            "• Sugarcane Seed Cane — PKR 4,200/100 setts\n"
            "• Vegetable Seed Combo — PKR 3,800/1kg\n\n"
            "All seeds are certified with high germination rates. "
            "Contact us on WhatsApp at +92 300 1234567 for bulk pricing."
        ),
    },
    {
        "keywords": ["fertilizer", "fertiliser", "npk", "urea", "dap", "manure", "compost", "zinc"],
        "answer": (
            "Our fertilizer range includes:\n"
            "• NPK Compound Fertilizer (20-20-20) — PKR 7,200/50kg\n"
            "• Urea Fertilizer (46% N) — PKR 4,800/50kg\n"
            "• DAP Fertilizer (18-46-0) — PKR 9,500/50kg\n"
            "• NPK Liquid Foliar Spray — PKR 3,200/5L\n"
            "• Organic Compost / Manure — PKR 1,800/50kg\n"
            "• Zinc Sulphate Micronutrient — PKR 5,400/25kg\n\n"
            "WhatsApp +92 300 1234567 for delivery to your farm."
        ),
    },
    {
        "keywords": ["pesticide", "insecticide", "herbicide", "fungicide", "weed", "spray", "miticide", "bug", "insect"],
        "answer": (
            "Crop protection products we offer:\n"
            "• Glyphosate Herbicide — PKR 6,800/5L\n"
            "• Chlorpyrifos Insecticide — PKR 2,400/1L\n"
            "• Copper Sulfate Fungicide — PKR 1,450/1kg\n"
            "• Abamectin Miticide — PKR 3,100/500ml\n"
            "• Neem-Based Bio-Pesticide (Organic) — PKR 2,800/1L\n\n"
            "Always follow label instructions. WhatsApp +92 300 1234567 for advice."
        ),
    },
    {
        "keywords": ["tractor", "harvester", "rotavator", "harrow", "leveler", "drill", "sprayer", "thresher", "machine", "machinery"],
        "answer": (
            "Farm machinery available:\n"
            "• John Deere 5050 Tractor (50 HP) — PKR 28,50,000\n"
            "• Rotavator (7ft) — PKR 1,85,000\n"
            "• Disc Harrow (8ft) — PKR 1,65,000\n"
            "• Combine Harvester — PKR 42,00,000\n"
            "• Laser Land Leveler — PKR 6,50,000\n"
            "• Automatic Seed Drill (9-row) — PKR 2,20,000\n"
            "• Boom Sprayer (400L) — PKR 1,45,000\n"
            "• Thresher Machine — PKR 1,95,000\n\n"
            "Financing options available. WhatsApp +92 300 1234567 for a demo."
        ),
    },
    {
        "keywords": ["irrigation", "drip", "sprinkler", "pivot", "pump", "tube-well", "tubewell", "solar pump", "water"],
        "answer": (
            "Irrigation equipment we supply:\n"
            "• Tube-well Drip Irrigation Kit (per acre) — PKR 95,000\n"
            "• Pivot Sprinkler System (per acre) — PKR 3,50,000\n"
            "• Diesel Water Pump (10 HP) — PKR 78,000\n"
            "• Solar Water Pump System (5 HP) — PKR 4,20,000\n"
            "• PVC Irrigation Pipe (4 inch) — PKR 145/ft\n\n"
            "Site survey available. WhatsApp +92 300 1234567 to schedule."
        ),
    },
    {
        "keywords": ["soil", "soil test", "ph", "plough", "spade", "hoe", "land tool"],
        "answer": (
            "Soil & land preparation tools:\n"
            "• Digital Soil Testing Kit (NPK + pH) — PKR 18,500\n"
            "• Hand Plough (Manual) — PKR 6,500\n"
            "• Spade & Hoe Set (5-piece) — PKR 2,800\n\n"
            "Soil testing helps optimize fertilizer use. WhatsApp +92 300 1234567."
        ),
    },
    {
        "keywords": ["harvest", "harvesting", "sickle", "picking", "cotton bag", "fruit pole"],
        "answer": (
            "Harvesting tools in stock:\n"
            "• Sickle (Harvesting Knife) — PKR 650\n"
            "• Cotton Picking Bags (25kg) — PKR 950\n"
            "• Fruit Picking Pole (Telescopic 3m) — PKR 3,200\n\n"
            "WhatsApp +92 300 1234567 for bulk harvesting season orders."
        ),
    },
    {
        "keywords": ["storage", "silo", "bag", "jute", "packaging", "pp bag", "warehouse"],
        "answer": (
            "Storage & packaging solutions:\n"
            "• Grain Storage Silo (10 Ton, Steel) — PKR 2,85,000\n"
            "• Jute Storage Bags (50kg) — PKR 180/bag\n"
            "• PP Woven Packaging Bags (50kg) — PKR 95/bag\n\n"
            "Bulk discounts available. WhatsApp +92 300 1234567."
        ),
    },
    {
        "keywords": ["animal feed", "cattle feed", "wanda", "poultry feed", "veterinary", "livestock", "dairy"],
        "answer": (
            "Animal feed & veterinary supplies:\n"
            "• Cattle Feed / Wanda (Premium) — PKR 4,200/50kg\n"
            "• Poultry Feed (Broiler Grower) — PKR 5,600/50kg\n"
            "• Veterinary Multivitamin Injection — PKR 850/100ml\n\n"
            "WhatsApp +92 300 1234567 to order for your livestock."
        ),
    },
    {
        "keywords": ["safety", "protective", "suit", "boots", "mask", "gear", "ppe"],
        "answer": (
            "Safety & protective gear for farm work:\n"
            "• Pesticide Spray Protective Suit — PKR 4,500\n"
            "• Rubber Farm Boots (Knee-High) — PKR 1,800\n"
            "• Dust & Pesticide Filter Mask — PKR 1,200\n\n"
            "Protect yourself during spraying season. WhatsApp +92 300 1234567."
        ),
    },
    {
        "keywords": ["gauge", "grade", "spec", "specification", "quality", "certified"],
        "answer": (
            "We work with certified products across all categories:\n"
            "• Seeds — certified hybrid and organic varieties\n"
            "• Fertilizers — standard NPK/Urea/DAP industrial grades\n"
            "• Machinery — branded equipment (John Deere and equivalents)\n"
            "• Pesticides — registered formulations, label-compliant\n\n"
            "WhatsApp +92 300 1234567 to discuss the right product for your crop."
        ),
    },
    {
        "keywords": ["price", "cost", "rate", "how much", "charges", "pkr", "bulk", "wholesale"],
        "answer": (
            "All prices are set by the AgriMart owner. "
            "Check the Inventory & Rates tab for a full list. "
            "Sample prices:\n"
            "• Seeds: PKR 3,800 – 12,500\n"
            "• Fertilizers: PKR 1,800 – 9,500\n"
            "• Pesticides: PKR 1,450 – 6,800\n"
            "• Machinery: PKR 1,45,000 – 42,00,000\n"
            "• Irrigation: PKR 145/ft – 4,20,000\n\n"
            "WhatsApp +92 300 1234567 for a custom bulk quote."
        ),
    },
    {
        "keywords": ["available", "stock", "order", "buy", "purchase", "delivery"],
        "answer": (
            "Standard stocked items are available immediately. "
            "Made-to-Order machinery takes 2–4 weeks depending on the model.\n\n"
            "Order via WhatsApp at +92 300 1234567 — we arrange farm delivery or pickup."
        ),
    },
    {
        "keywords": ["product", "catalog", "items", "offer", "sell", "list"],
        "answer": f"Here is our full product catalog:\n\n{_CATALOG_LIST}\n\n"
                  "WhatsApp us at +92 300 1234567 for bulk orders or quotes.",
    },
    {
        "keywords": ["contact", "whatsapp", "phone", "reach", "number", "location"],
        "answer": (
            "You can reach AgriMart Pakistan on WhatsApp at +92 300 1234567. "
            "We typically respond within a few hours. "
            "You can also use the WhatsApp button on this page."
        ),
    },
    {
        "keywords": ["crop", "yield", "advice", "recommend", "which fertilizer", "best for"],
        "answer": (
            "For crop-specific advice:\n"
            "• Wheat & Rice: Urea + DAP at sowing, NPK foliar spray at growth stage\n"
            "• Cotton: BT seed + Chlorpyrifos for sucking pest control\n"
            "• Vegetables: Organic compost + Neem-based bio-pesticide recommended\n\n"
            "Our team can recommend a full input package. WhatsApp +92 300 1234567."
        ),
    },
]

FALLBACK = (
    "Thank you for your question! For detailed assistance, please contact "
    "AgriMart Pakistan on WhatsApp at +92 300 1234567 — "
    "our team will be happy to help you with any seed, fertilizer, machinery, or irrigation inquiry."
)


# ──────────────────────────────────────────────────────────────────────────────
# MAIN ANSWER FUNCTION
# ──────────────────────────────────────────────────────────────────────────────

_FAQ_DATASET = None  # lazily built once


def _get_faq() -> list:
    global _FAQ_DATASET
    if _FAQ_DATASET is None:
        _FAQ_DATASET = build_faq_dataset()
    return _FAQ_DATASET


def answer_customer(question: str) -> str:
    """
    Two-stage answering pipeline — no API or internet required:
    1. Keyword-match against the static KNOWLEDGE base (fast, high precision).
    2. Cosine-similarity search over the 200-entry FAQ dataset (broader coverage).
    Returns the best answer or a WhatsApp fallback.
    """
    q = question.lower()

    # Stage 1 — keyword match
    for entry in KNOWLEDGE:
        if any(kw in q for kw in entry["keywords"]):
            return entry["answer"]

    # Stage 2 — cosine similarity over FAQ
    faq = _get_faq()
    user_tokens = clean_text(question)
    if not user_tokens:
        return FALLBACK

    user_vec = Counter(user_tokens)
    best_score = -1.0
    best_answer = ""
    best_q = ""

    for item in faq:
        faq_vec = Counter(clean_text(item["question"]))
        score = cosine_similarity(user_vec, faq_vec)
        if score > best_score:
            best_score = score
            best_answer = item["answer"]
            best_q = item["question"]

    if best_score < 0.15:
        return FALLBACK

    return (
        f"**Matched:** *\"{best_q}\"*  *(similarity: {best_score:.2f})*\n\n"
        f"💬 {best_answer}"
    )
