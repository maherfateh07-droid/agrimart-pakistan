"""
Product catalog for AgriMart Pakistan.
Categories: Seeds, Fertilizers, Pesticides, Farm Machinery, Irrigation Equipment,
            Soil & Land Tools, Harvesting Tools, Storage & Packaging,
            Animal Feed & Veterinary, Safety & Protective Gear.
Each entry includes item_id, name, category, spec, price (PKR), and availability.
Prices are set by the AgriMart owner.
"""

PRODUCT_CATALOG = [

    # ─── SEEDS ────────────────────────────────────────────────────────────────
    {
        "item_id": "SD001",
        "name": "Hybrid Wheat Seed (Premium)",
        "category": "Seeds",
        "gauge": "Certified Hybrid",
        "specifications": "40kg bag, high-yield variety, rust-resistant, 95% germination",
        "price": 6500,
        "availability": "Available"
    },
    {
        "item_id": "SD002",
        "name": "Basmati Rice Seed (Super)",
        "category": "Seeds",
        "gauge": "Certified Basmati",
        "specifications": "20kg bag, long-grain aromatic variety, export quality",
        "price": 8200,
        "availability": "Available"
    },
    {
        "item_id": "SD003",
        "name": "Hybrid Maize Seed",
        "category": "Seeds",
        "gauge": "Genetically Modified (GMO)",
        "specifications": "10kg bag, drought-tolerant hybrid, high cob density",
        "price": 9800,
        "availability": "Available"
    },
    {
        "item_id": "SD004",
        "name": "Cotton Seed (BT Variety)",
        "category": "Seeds",
        "gauge": "Bt Cotton",
        "specifications": "5kg bag, pest-resistant genetically modified seed",
        "price": 12500,
        "availability": "Made to Order"
    },
    {
        "item_id": "SD005",
        "name": "Sugarcane Seed Cane",
        "category": "Seeds",
        "gauge": "Standard Organic",
        "specifications": "Per 100 setts, disease-free certified cane stalks",
        "price": 4200,
        "availability": "Available"
    },
    {
        "item_id": "SD006",
        "name": "Vegetable Seed Combo (Tomato/Potato)",
        "category": "Seeds",
        "gauge": "Premium Export Grade",
        "specifications": "1kg pack, high-yield F1 hybrid vegetable seeds",
        "price": 3800,
        "availability": "Available"
    },

    # ─── FERTILIZERS ──────────────────────────────────────────────────────────
    {
        "item_id": "FT001",
        "name": "NPK Compound Fertilizer (20-20-20)",
        "category": "Fertilizers",
        "gauge": "50kg Bag",
        "specifications": "Balanced macronutrient blend for all major crops",
        "price": 7200,
        "availability": "Available"
    },
    {
        "item_id": "FT002",
        "name": "Urea Fertilizer (46% N)",
        "category": "Fertilizers",
        "gauge": "50kg Bag",
        "specifications": "High nitrogen content, fast-release granules",
        "price": 4800,
        "availability": "Available"
    },
    {
        "item_id": "FT003",
        "name": "DAP Fertilizer (18-46-0)",
        "category": "Fertilizers",
        "gauge": "50kg Bag",
        "specifications": "Diammonium phosphate, ideal for sowing stage",
        "price": 9500,
        "availability": "Available"
    },
    {
        "item_id": "FT004",
        "name": "NPK Liquid Fertilizer (Foliar Spray)",
        "category": "Fertilizers",
        "gauge": "5 Litre Can",
        "specifications": "Fast-absorbing liquid concentrate, dilute 1:200",
        "price": 3200,
        "availability": "Available"
    },
    {
        "item_id": "FT005",
        "name": "Organic Compost / Farmyard Manure",
        "category": "Fertilizers",
        "gauge": "Per 50kg Bag",
        "specifications": "Fully decomposed organic manure, improves soil structure",
        "price": 1800,
        "availability": "Available"
    },
    {
        "item_id": "FT006",
        "name": "Zinc Sulphate Micronutrient",
        "category": "Fertilizers",
        "gauge": "25kg Bag",
        "specifications": "Corrects zinc deficiency, boosts grain filling in cereals",
        "price": 5400,
        "availability": "Made to Order"
    },

    # ─── PESTICIDES & CROP PROTECTION ────────────────────────────────────────
    {
        "item_id": "PS001",
        "name": "Glyphosate Herbicide",
        "category": "Pesticides",
        "gauge": "5 Litre Can",
        "specifications": "Broad-spectrum systemic weed killer, pre-sowing use",
        "price": 6800,
        "availability": "Available"
    },
    {
        "item_id": "PS002",
        "name": "Chlorpyrifos Insecticide",
        "category": "Pesticides",
        "gauge": "1 Litre Bottle",
        "specifications": "Controls borers, aphids, and sucking pests",
        "price": 2400,
        "availability": "Available"
    },
    {
        "item_id": "PS003",
        "name": "Copper Sulfate Fungicide",
        "category": "Pesticides",
        "gauge": "1kg Pack",
        "specifications": "Controls fungal blight and leaf spot diseases",
        "price": 1450,
        "availability": "Available"
    },
    {
        "item_id": "PS004",
        "name": "Abamectin Miticide",
        "category": "Pesticides",
        "gauge": "500ml Bottle",
        "specifications": "Effective against mites and whiteflies on vegetables",
        "price": 3100,
        "availability": "Available"
    },
    {
        "item_id": "PS005",
        "name": "Neem-Based Bio-Pesticide",
        "category": "Pesticides",
        "gauge": "1 Litre Bottle",
        "specifications": "Organic, eco-friendly pest control, safe for export crops",
        "price": 2800,
        "availability": "Available"
    },

    # ─── FARM MACHINERY ───────────────────────────────────────────────────────
    {
        "item_id": "MC001",
        "name": "John Deere 5050 Tractor",
        "category": "Farm Machinery",
        "gauge": "50 HP",
        "specifications": "4-wheel drive, diesel engine, power steering, 3-year warranty",
        "price": 2850000,
        "availability": "Made to Order"
    },
    {
        "item_id": "MC002",
        "name": "Rotavator (Soil Tiller)",
        "category": "Farm Machinery",
        "gauge": "7 Feet Working Width",
        "specifications": "Heavy-duty blades, tractor-mounted, suitable for all soil types",
        "price": 185000,
        "availability": "Available"
    },
    {
        "item_id": "MC003",
        "name": "Disc Harrow",
        "category": "Farm Machinery",
        "gauge": "20 Disc, 8 Feet",
        "specifications": "Heavy offset disc harrow for primary tillage",
        "price": 165000,
        "availability": "Available"
    },
    {
        "item_id": "MC004",
        "name": "Combine Harvester",
        "category": "Farm Machinery",
        "gauge": "Self-Propelled",
        "specifications": "Wheat/rice harvesting, threshing, and cleaning in one pass",
        "price": 4200000,
        "availability": "Made to Order"
    },
    {
        "item_id": "MC005",
        "name": "Laser Land Leveler",
        "category": "Farm Machinery",
        "gauge": "GPS/Laser Guided",
        "specifications": "Precision land leveling, reduces water usage by up to 30%",
        "price": 650000,
        "availability": "Made to Order"
    },
    {
        "item_id": "MC006",
        "name": "Automatic Seed Drill",
        "category": "Farm Machinery",
        "gauge": "9-Row, 7 Feet",
        "specifications": "Combined seed and fertilizer drill, adjustable row spacing",
        "price": 220000,
        "availability": "Available"
    },
    {
        "item_id": "MC007",
        "name": "Boom Sprayer",
        "category": "Farm Machinery",
        "gauge": "400 Litre Tank, 12m Boom",
        "specifications": "Tractor-mounted, adjustable nozzle spacing, even spray coverage",
        "price": 145000,
        "availability": "Available"
    },
    {
        "item_id": "MC008",
        "name": "Thresher Machine",
        "category": "Farm Machinery",
        "gauge": "Multi-Crop",
        "specifications": "Wheat, rice, and pulses threshing, PTO/engine driven",
        "price": 195000,
        "availability": "Available"
    },

    # ─── IRRIGATION EQUIPMENT ─────────────────────────────────────────────────
    {
        "item_id": "IR001",
        "name": "Tube-well Drip Irrigation Kit",
        "category": "Irrigation Equipment",
        "gauge": "Per Acre Coverage",
        "specifications": "Complete drip system with filters, mainline, and emitters",
        "price": 95000,
        "availability": "Available"
    },
    {
        "item_id": "IR002",
        "name": "Pivot Sprinkler System",
        "category": "Irrigation Equipment",
        "gauge": "Per Acre Coverage",
        "specifications": "Center-pivot rotating sprinkler, uniform water distribution",
        "price": 350000,
        "availability": "Made to Order"
    },
    {
        "item_id": "IR003",
        "name": "Diesel Water Pump (Tube-well)",
        "category": "Irrigation Equipment",
        "gauge": "10 HP",
        "specifications": "Self-priming centrifugal pump, high discharge rate",
        "price": 78000,
        "availability": "Available"
    },
    {
        "item_id": "IR004",
        "name": "Solar Water Pump System",
        "category": "Irrigation Equipment",
        "gauge": "5 HP Solar",
        "specifications": "Off-grid solar panel + submersible pump combo",
        "price": 420000,
        "availability": "Made to Order"
    },
    {
        "item_id": "IR005",
        "name": "PVC Irrigation Pipe (Per Foot)",
        "category": "Irrigation Equipment",
        "gauge": "4 inch Diameter",
        "specifications": "High-pressure rated, UV-resistant PVC pipe",
        "price": 145,
        "availability": "Available"
    },

    # ─── SOIL & LAND TOOLS ────────────────────────────────────────────────────
    {
        "item_id": "SL001",
        "name": "Soil Testing Kit (Digital)",
        "category": "Soil & Land Tools",
        "gauge": "NPK + pH Meter",
        "specifications": "Field-portable, tests nitrogen, phosphorus, potassium, and pH",
        "price": 18500,
        "availability": "Available"
    },
    {
        "item_id": "SL002",
        "name": "Hand Plough (Manual)",
        "category": "Soil & Land Tools",
        "gauge": "Heavy Duty MS Steel",
        "specifications": "Traditional manual plough for small plots",
        "price": 6500,
        "availability": "Available"
    },
    {
        "item_id": "SL003",
        "name": "Spade & Hoe Set",
        "category": "Soil & Land Tools",
        "gauge": "Carbon Steel",
        "specifications": "5-piece hand tool set for digging and weeding",
        "price": 2800,
        "availability": "Available"
    },

    # ─── HARVESTING TOOLS ─────────────────────────────────────────────────────
    {
        "item_id": "HV001",
        "name": "Sickle (Harvesting Knife)",
        "category": "Harvesting Tools",
        "gauge": "Carbon Steel Blade",
        "specifications": "Curved blade, wooden handle, for wheat and rice cutting",
        "price": 650,
        "availability": "Available"
    },
    {
        "item_id": "HV002",
        "name": "Cotton Picking Bags",
        "category": "Harvesting Tools",
        "gauge": "Per Bag",
        "specifications": "Heavy canvas, shoulder strap, 25kg capacity",
        "price": 950,
        "availability": "Available"
    },
    {
        "item_id": "HV003",
        "name": "Fruit Picking Pole",
        "category": "Harvesting Tools",
        "gauge": "Telescopic 3m",
        "specifications": "Adjustable length, padded basket attachment",
        "price": 3200,
        "availability": "Available"
    },

    # ─── STORAGE & PACKAGING ──────────────────────────────────────────────────
    {
        "item_id": "ST001",
        "name": "Grain Storage Silo (Steel)",
        "category": "Storage & Packaging",
        "gauge": "10 Ton Capacity",
        "specifications": "Galvanized steel, weatherproof, pest-resistant seal",
        "price": 285000,
        "availability": "Made to Order"
    },
    {
        "item_id": "ST002",
        "name": "Jute Storage Bags (Per Bag)",
        "category": "Storage & Packaging",
        "gauge": "50kg Capacity",
        "specifications": "Breathable jute material, ideal for grain storage",
        "price": 180,
        "availability": "Available"
    },
    {
        "item_id": "ST003",
        "name": "PP Woven Packaging Bags (Per Bag)",
        "category": "Storage & Packaging",
        "gauge": "50kg Capacity",
        "specifications": "Polypropylene woven, moisture-resistant, printable",
        "price": 95,
        "availability": "Available"
    },

    # ─── ANIMAL FEED & VETERINARY ─────────────────────────────────────────────
    {
        "item_id": "AF001",
        "name": "Cattle Feed (Wanda) — Premium",
        "category": "Animal Feed & Veterinary",
        "gauge": "50kg Bag",
        "specifications": "Balanced ration for dairy cattle, increases milk yield",
        "price": 4200,
        "availability": "Available"
    },
    {
        "item_id": "AF002",
        "name": "Poultry Feed (Broiler Grower)",
        "category": "Animal Feed & Veterinary",
        "gauge": "50kg Bag",
        "specifications": "High-protein formula for broiler weight gain",
        "price": 5600,
        "availability": "Available"
    },
    {
        "item_id": "AF003",
        "name": "Veterinary Multivitamin Injection",
        "category": "Animal Feed & Veterinary",
        "gauge": "100ml Vial",
        "specifications": "For cattle and goats, boosts immunity and growth",
        "price": 850,
        "availability": "Available"
    },

    # ─── SAFETY & PROTECTIVE GEAR ─────────────────────────────────────────────
    {
        "item_id": "SF001",
        "name": "Pesticide Spray Protective Suit",
        "category": "Safety & Protective Gear",
        "gauge": "Full Body Coverall",
        "specifications": "Chemical-resistant fabric, includes gloves and mask",
        "price": 4500,
        "availability": "Available"
    },
    {
        "item_id": "SF002",
        "name": "Rubber Farm Boots",
        "category": "Safety & Protective Gear",
        "gauge": "Knee-High",
        "specifications": "Waterproof, anti-slip sole, for fieldwork in wet conditions",
        "price": 1800,
        "availability": "Available"
    },
    {
        "item_id": "SF003",
        "name": "Dust & Pesticide Filter Mask",
        "category": "Safety & Protective Gear",
        "gauge": "N95 + Carbon Filter",
        "specifications": "Reusable respirator mask, replaceable filter cartridges",
        "price": 1200,
        "availability": "Available"
    },
]
