# data/soil_database.py
# Comprehensive Indian Region-wise Soil & Crop Database
# Ported from soilDatabase.js — based on ICAR real agricultural data

SOIL_DATABASE = {

    # ══════════════════════ WEST BENGAL ══════════════════════
    "west bengal": {
        "default": {
            "soilType": "Alluvial Soil",
            "ph": {"min": 6.0, "max": 7.5},
            "moisture": {"min": 55, "max": 75},
            "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "Medium"},
            "crops": [
                {"name": "Rice",    "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Jute",    "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                {"name": "Tea",     "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400"},
                {"name": "Potato",  "suitability": "High",   "season": "Rabi",      "image": "https://images.unsplash.com/photo-1518977676601-b53f82ber40?w=400"},
                {"name": "Mustard", "suitability": "Medium", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
            ],
        },
        "districts": {
            "kolkata": {
                "soilType": "Coastal Alluvial Soil",
                "ph": {"min": 6.5, "max": 7.8},
                "moisture": {"min": 65, "max": 85},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "High"},
                "crops": [
                    {"name": "Rice",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Vegetables", "suitability": "High",   "season": "All Year",  "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                    {"name": "Jute",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                    {"name": "Banana",     "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400"},
                    {"name": "Coconut",    "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
                ],
            },
            "howrah": {
                "soilType": "Gangetic Alluvial Soil",
                "ph": {"min": 6.3, "max": 7.5},
                "moisture": {"min": 60, "max": 80},
                "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "Medium"},
                "crops": [
                    {"name": "Rice",    "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Potato",  "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1518977676601-b53f82ber40?w=400"},
                    {"name": "Jute",    "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                    {"name": "Sesame",  "suitability": "Medium", "season": "Kharif", "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                ],
            },
            "bardhaman": {
                "soilType": "Old Alluvial Soil",
                "ph": {"min": 5.8, "max": 7.0},
                "moisture": {"min": 50, "max": 70},
                "nutrients": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "Medium"},
                "crops": [
                    {"name": "Rice",    "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Wheat",   "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Potato",  "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1518977676601-b53f82ber40?w=400"},
                    {"name": "Mustard", "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
                    {"name": "Lentil",  "suitability": "Medium", "season": "Rabi",   "image": "https://images.unsplash.com/photo-1515543904397-7a38a1084308?w=400"},
                ],
            },
            "darjeeling": {
                "soilType": "Mountain Forest Soil",
                "ph": {"min": 4.5, "max": 6.0},
                "moisture": {"min": 70, "max": 90},
                "nutrients": {"nitrogen": "High", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Tea",      "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400"},
                    {"name": "Cardamom", "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                    {"name": "Orange",   "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1547514701-42782101795e?w=400"},
                    {"name": "Ginger",   "suitability": "Medium", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                ],
            },
            "siliguri": {
                "soilType": "Terai Alluvial Soil",
                "ph": {"min": 5.5, "max": 6.8},
                "moisture": {"min": 60, "max": 80},
                "nutrients": {"nitrogen": "High", "phosphorus": "Medium", "potassium": "High"},
                "crops": [
                    {"name": "Tea",       "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1564890369478-c89ca6d9cde9?w=400"},
                    {"name": "Rice",      "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Pineapple", "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1550258987-190a2d41a8ba?w=400"},
                    {"name": "Ginger",    "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ MAHARASHTRA ══════════════════════
    "maharashtra": {
        "default": {
            "soilType": "Black Cotton Soil (Regur)",
            "ph": {"min": 7.0, "max": 8.5},
            "moisture": {"min": 35, "max": 55},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "High"},
            "crops": [
                {"name": "Cotton",         "suitability": "High",   "season": "Kharif",      "image": "https://images.unsplash.com/photo-1595258655624-80e4575b7e13?w=400"},
                {"name": "Sugarcane",      "suitability": "High",   "season": "Perennial",   "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                {"name": "Soybean",        "suitability": "High",   "season": "Kharif",      "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                {"name": "Jowar (Sorghum)","suitability": "High",   "season": "Kharif/Rabi", "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                {"name": "Onion",          "suitability": "High",   "season": "Rabi",        "image": "https://images.unsplash.com/photo-1618512496248-a07fe83aa8cb?w=400"},
            ],
        },
        "districts": {
            "mumbai": {
                "soilType": "Coastal Laterite Soil",
                "ph": {"min": 5.5, "max": 6.8},
                "moisture": {"min": 65, "max": 85},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Rice",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Coconut",    "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
                    {"name": "Mango",      "suitability": "High",   "season": "Summer",    "image": "https://images.unsplash.com/photo-1553279768-865429fa0078?w=400"},
                    {"name": "Vegetables", "suitability": "Medium", "season": "All Year",  "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                ],
            },
            "pune": {
                "soilType": "Red Laterite Soil",
                "ph": {"min": 6.0, "max": 7.2},
                "moisture": {"min": 40, "max": 60},
                "nutrients": {"nitrogen": "Medium", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Sugarcane",   "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                    {"name": "Grapes",      "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1537640538966-79f369143f8f?w=400"},
                    {"name": "Pomegranate", "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1541344999736-83eca272f6fc?w=400"},
                    {"name": "Wheat",       "suitability": "Medium", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Bajra",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                ],
            },
            "nagpur": {
                "soilType": "Black Cotton Soil (Deep)",
                "ph": {"min": 7.5, "max": 8.5},
                "moisture": {"min": 30, "max": 50},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "High"},
                "crops": [
                    {"name": "Cotton",   "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1595258655624-80e4575b7e13?w=400"},
                    {"name": "Orange",   "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1547514701-42782101795e?w=400"},
                    {"name": "Soybean",  "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                    {"name": "Wheat",    "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Chickpea", "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1515543904397-7a38a1084308?w=400"},
                ],
            },
            "nashik": {
                "soilType": "Red & Black Mixed Soil",
                "ph": {"min": 6.5, "max": 7.8},
                "moisture": {"min": 35, "max": 55},
                "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "Medium"},
                "crops": [
                    {"name": "Grapes", "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1537640538966-79f369143f8f?w=400"},
                    {"name": "Onion",  "suitability": "High",   "season": "Rabi",      "image": "https://images.unsplash.com/photo-1618512496248-a07fe83aa8cb?w=400"},
                    {"name": "Tomato", "suitability": "High",   "season": "All Year",  "image": "https://images.unsplash.com/photo-1546094096-0df4bcaaa337?w=400"},
                    {"name": "Wheat",  "suitability": "Medium", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Bajra",  "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ UTTAR PRADESH ══════════════════════
    "uttar pradesh": {
        "default": {
            "soilType": "Alluvial Soil (Indo-Gangetic)",
            "ph": {"min": 7.0, "max": 8.5},
            "moisture": {"min": 40, "max": 65},
            "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "High"},
            "crops": [
                {"name": "Wheat",     "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Rice",      "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Sugarcane", "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                {"name": "Potato",    "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1518977676601-b53f82ber40?w=400"},
                {"name": "Mustard",   "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
            ],
        },
        "districts": {
            "lucknow": {
                "soilType": "Alluvial Loamy Soil",
                "ph": {"min": 7.2, "max": 8.2},
                "moisture": {"min": 42, "max": 62},
                "nutrients": {"nitrogen": "Medium", "phosphorus": "High", "potassium": "High"},
                "crops": [
                    {"name": "Wheat",      "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Rice",       "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Mango",      "suitability": "High", "season": "Summer",    "image": "https://images.unsplash.com/photo-1553279768-865429fa0078?w=400"},
                    {"name": "Sugarcane",  "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                    {"name": "Vegetables", "suitability": "High", "season": "All Year",  "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                ],
            },
            "varanasi": {
                "soilType": "Older Alluvial (Bangar)",
                "ph": {"min": 7.5, "max": 8.5},
                "moisture": {"min": 38, "max": 58},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "High"},
                "crops": [
                    {"name": "Wheat",      "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Rice",       "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Betel Leaf", "suitability": "High", "season": "Perennial", "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                    {"name": "Chickpea",   "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1515543904397-7a38a1084308?w=400"},
                ],
            },
            "agra": {
                "soilType": "Sandy Loam Alluvial",
                "ph": {"min": 7.5, "max": 8.8},
                "moisture": {"min": 25, "max": 45},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "High"},
                "crops": [
                    {"name": "Wheat",   "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Mustard", "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
                    {"name": "Bajra",   "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                    {"name": "Potato",  "suitability": "Medium", "season": "Rabi",   "image": "https://images.unsplash.com/photo-1518977676601-b53f82ber40?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ KARNATAKA ══════════════════════
    "karnataka": {
        "default": {
            "soilType": "Red Soil",
            "ph": {"min": 5.5, "max": 7.0},
            "moisture": {"min": 30, "max": 55},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "Low"},
            "crops": [
                {"name": "Ragi (Finger Millet)", "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                {"name": "Coffee",               "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1447933601403-0c6688de566e?w=400"},
                {"name": "Rice",                 "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Sugarcane",            "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                {"name": "Coconut",              "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
            ],
        },
        "districts": {
            "bengaluru": {
                "soilType": "Red Sandy Loam",
                "ph": {"min": 5.5, "max": 6.8},
                "moisture": {"min": 30, "max": 50},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Ragi",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                    {"name": "Grapes",     "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1537640538966-79f369143f8f?w=400"},
                    {"name": "Vegetables", "suitability": "High",   "season": "All Year",  "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                    {"name": "Flowers",    "suitability": "High",   "season": "All Year",  "image": "https://images.unsplash.com/photo-1490750967868-88df5691cc4c?w=400"},
                    {"name": "Mulberry",   "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                ],
            },
            "mysore": {
                "soilType": "Black & Red Mixed Soil",
                "ph": {"min": 6.0, "max": 7.5},
                "moisture": {"min": 35, "max": 55},
                "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "Medium"},
                "crops": [
                    {"name": "Sugarcane", "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                    {"name": "Rice",      "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Ragi",      "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                    {"name": "Turmeric",  "suitability": "Medium", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ TAMIL NADU ══════════════════════
    "tamil nadu": {
        "default": {
            "soilType": "Red Loamy Soil",
            "ph": {"min": 5.5, "max": 7.5},
            "moisture": {"min": 30, "max": 60},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "Medium"},
            "crops": [
                {"name": "Rice",      "suitability": "High",   "season": "Kharif/Rabi", "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Banana",    "suitability": "High",   "season": "Perennial",   "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400"},
                {"name": "Sugarcane", "suitability": "High",   "season": "Perennial",   "image": "https://images.unsplash.com/photo-1600021386498-74c2c70f76b8?w=400"},
                {"name": "Coconut",   "suitability": "High",   "season": "Perennial",   "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
                {"name": "Groundnut", "suitability": "Medium", "season": "Kharif",      "image": "https://images.unsplash.com/photo-1567892320421-1c657571ea4e?w=400"},
            ],
        },
        "districts": {
            "chennai": {
                "soilType": "Coastal Sandy Soil",
                "ph": {"min": 6.5, "max": 8.0},
                "moisture": {"min": 50, "max": 70},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Rice",       "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                    {"name": "Coconut",    "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
                    {"name": "Banana",     "suitability": "Medium", "season": "Perennial", "image": "https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=400"},
                    {"name": "Vegetables", "suitability": "Medium", "season": "All Year",  "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ RAJASTHAN ══════════════════════
    "rajasthan": {
        "default": {
            "soilType": "Arid Sandy Soil",
            "ph": {"min": 7.5, "max": 9.0},
            "moisture": {"min": 10, "max": 30},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
            "crops": [
                {"name": "Bajra",    "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                {"name": "Mustard",  "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
                {"name": "Wheat",    "suitability": "Medium", "season": "Rabi",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Jowar",    "suitability": "Medium", "season": "Kharif", "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                {"name": "Chickpea", "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1515543904397-7a38a1084308?w=400"},
            ],
        },
        "districts": {
            "jaipur": {
                "soilType": "Sandy Loam",
                "ph": {"min": 7.5, "max": 8.5},
                "moisture": {"min": 15, "max": 35},
                "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
                "crops": [
                    {"name": "Wheat",    "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                    {"name": "Mustard",  "suitability": "High",   "season": "Rabi",   "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
                    {"name": "Bajra",    "suitability": "High",   "season": "Kharif", "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                    {"name": "Chickpea", "suitability": "Medium", "season": "Rabi",   "image": "https://images.unsplash.com/photo-1515543904397-7a38a1084308?w=400"},
                ],
            },
        },
    },

    # ══════════════════════ PUNJAB ══════════════════════
    "punjab": {
        "default": {
            "soilType": "Alluvial Soil (Fertile)",
            "ph": {"min": 7.0, "max": 8.5},
            "moisture": {"min": 40, "max": 65},
            "nutrients": {"nitrogen": "High", "phosphorus": "High", "potassium": "High"},
            "crops": [
                {"name": "Wheat",   "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Rice",    "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Maize",   "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1551754655-cd27e38d2076?w=400"},
                {"name": "Cotton",  "suitability": "High", "season": "Kharif",    "image": "https://images.unsplash.com/photo-1595258655624-80e4575b7e13?w=400"},
                {"name": "Mustard", "suitability": "High", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
            ],
        },
    },

    # ══════════════════════ GUJARAT ══════════════════════
    "gujarat": {
        "default": {
            "soilType": "Black & Sandy Mixed Soil",
            "ph": {"min": 7.0, "max": 8.5},
            "moisture": {"min": 25, "max": 50},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Medium", "potassium": "High"},
            "crops": [
                {"name": "Cotton",    "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1595258655624-80e4575b7e13?w=400"},
                {"name": "Groundnut", "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1567892320421-1c657571ea4e?w=400"},
                {"name": "Wheat",     "suitability": "Medium", "season": "Rabi",      "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Bajra",     "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
                {"name": "Mango",     "suitability": "High",   "season": "Summer",    "image": "https://images.unsplash.com/photo-1553279768-865429fa0078?w=400"},
            ],
        },
    },

    # ══════════════════════ KERALA ══════════════════════
    "kerala": {
        "default": {
            "soilType": "Laterite Soil",
            "ph": {"min": 4.5, "max": 6.5},
            "moisture": {"min": 60, "max": 85},
            "nutrients": {"nitrogen": "Low", "phosphorus": "Low", "potassium": "Medium"},
            "crops": [
                {"name": "Coconut",   "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1560769629-975ec94e6a86?w=400"},
                {"name": "Rice",      "suitability": "High",   "season": "Kharif",    "image": "https://images.unsplash.com/photo-1536304993881-460e4e1d1b41?w=400"},
                {"name": "Rubber",    "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1530836369250-ef72a3f5cda8?w=400"},
                {"name": "Pepper",    "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
                {"name": "Cardamom",  "suitability": "High",   "season": "Perennial", "image": "https://images.unsplash.com/photo-1615485290382-441e4d049cb5?w=400"},
            ],
        },
    },

    # ══════════════════════ DELHI ══════════════════════
    "delhi": {
        "default": {
            "soilType": "Alluvial Sandy Loam",
            "ph": {"min": 7.2, "max": 8.5},
            "moisture": {"min": 30, "max": 55},
            "nutrients": {"nitrogen": "Medium", "phosphorus": "Medium", "potassium": "Medium"},
            "crops": [
                {"name": "Wheat",      "suitability": "High",   "season": "Rabi",     "image": "https://images.unsplash.com/photo-1574323347407-f5e1ad6d020b?w=400"},
                {"name": "Vegetables", "suitability": "High",   "season": "All Year", "image": "https://images.unsplash.com/photo-1540420773420-3366772f4999?w=400"},
                {"name": "Mustard",    "suitability": "Medium", "season": "Rabi",     "image": "https://images.unsplash.com/photo-1591857177580-dc82b9ac4e1e?w=400"},
                {"name": "Bajra",      "suitability": "Medium", "season": "Kharif",   "image": "https://images.unsplash.com/photo-1586201375761-83865001e31c?w=400"},
            ],
        },
    },
}


def get_soil_data_for_location(city: str, state: str) -> dict | None:
    """
    Returns soil data for a given city/state.
    Checks district-level first, falls back to state default.
    Mirrors getSoilDataForLocation() from soilDatabase.js
    """
    state_key = state.lower().strip()
    city_key = city.lower().strip()

    state_data = SOIL_DATABASE.get(state_key)
    if not state_data:
        return None

    # Try district-level match first
    districts = state_data.get("districts", {})
    if city_key in districts:
        return districts[city_key]

    # Partial match (e.g. "bengaluru urban" matches "bengaluru")
    for district_name, district_data in districts.items():
        if district_name in city_key or city_key in district_name:
            return district_data

    # Fall back to state default
    return state_data.get("default")
