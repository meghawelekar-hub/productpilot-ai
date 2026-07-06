from dotenv import load_dotenv
import os
import re
from google import genai

from agents.coordinator import choose_agent
from agents.comparison_agent import handle_request as comparison_handle
from agents.price_agent import handle_request as price_handle
from agents.search_agent import handle_request as search_handle

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

KNOWN_PRODUCT_MODELS = [
    "Samsung Galaxy S23 FE",
    "OnePlus 12R",
    "Nothing Phone (2)"
]

KNOWN_BRANDS = [
    "Samsung",
    "Apple",
    "OnePlus",
    "Nothing",
    "Google",
    "Xiaomi",
    "Motorola",
    "Realme",
    "Oppo",
    "Vivo"
]

KNOWN_PRODUCTS = {
    "phone": [
        "phone",
        "phones",
        "mobile",
        "mobiles",
        "smartphone",
        "smartphones",
        "iphone",
        "android"
    ],
    "laptop": [
        "laptop",
        "laptops",
        "notebook",
        "notebooks"
    ],
    "tablet": [
        "tablet",
        "tablets",
        "ipad",
        "ipads"
    ],
    "watch": [
        "watch",
        "watches",
        "smartwatch",
        "smartwatches"
    ],
    "earbuds": [
        "earbuds",
        "earbud",
        "buds",
        "headphones"
    ]
}

KNOWN_FEATURES = {
    "camera": [
        "camera",
        "photo",
        "photos",
        "photography"
    ],
    "battery": [
        "battery",
        "battery life",
        "long battery",
        "lasting battery"
    ],
    "gaming": [
        "gaming",
        "games",
        "gamer"
    ],
    "display": [
        "display",
        "screen",
        "amoled"
    ],
    "fast_charging": [
        "fast charging",
        "quick charging",
        "super fast charging"
    ]
}

INTENTS = {
    "recommendation": [
        "recommend",
        "suggest",
        "show",
        "best",
        "top"
    ],
    "compare": [
        "compare",
        "vs",
        "difference"
    ],
    "price_check": [
        "price",
        "cost",
        "how much"
    ]
}


def detect_intent(user_input):
    text = user_input.lower()

    for intent, keywords in INTENTS.items():
        for keyword in keywords:
            if keyword in text:
                return intent

    return "unknown"


def detect_brands(user_input):
    detected_brands = []
    text = user_input.lower()

    for brand in KNOWN_BRANDS:
        if brand.lower() in text:
            detected_brands.append(brand)

    return detected_brands


def detect_product(user_input):

    text = user_input.lower()

    # First look for specific product models
    for model in KNOWN_PRODUCT_MODELS:
        if model.lower() in text:
            return model

    # Otherwise detect product category
    for product, keywords in KNOWN_PRODUCTS.items():

        for keyword in keywords:

            if keyword in text:
                return product

    return None

def detect_features(user_input):
    detected_features = []
    text = user_input.lower()

    for feature, keywords in KNOWN_FEATURES.items():
        for keyword in keywords:
            if keyword in text:
                detected_features.append(feature)
                break

    return detected_features


def extract_budget(user_input):
    text = user_input.replace(",", "")

    match = re.search(r"\d+", text)

    if match:
        return int(match.group())

    return None


def run_agent(user_input: str):
    """
    Main coordinator.
    Detects user intent and entities,
    selects the appropriate specialized agent,
    and returns the response.
    """

    intent = detect_intent(user_input)

    brands = detect_brands(user_input)
    budget = extract_budget(user_input)
    product = detect_product(user_input)
    features = detect_features(user_input)

    selected_agent = choose_agent(intent)

    if selected_agent == "price":
        brand = brands[0] if brands else None

        return price_handle(
            brand=brand,
            product=product
        )

    elif selected_agent == "comparison":
        return comparison_handle(
            brands=brands,
            product=product,
            budget=budget,
            features=features
        )

    elif selected_agent == "search":
        brand = brands[0] if brands else None

        return search_handle(
            product=product,
            brand=brand,
            budget=budget,
            features=features
        )

    elif selected_agent == "general":
        response = client.models.generate_content(
            model="models/gemini-2.5-flash",
            contents=user_input
        )

        return response.text

    return "Unexpected error: No suitable agent found."