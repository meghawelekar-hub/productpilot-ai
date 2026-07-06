from skills.product_search import search_products
from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


# =========================
# 1. PRODUCT SEARCH TOOL
# =========================
def search_products_tool(input_data):
    """
    MCP wrapper around the product search skill.
    """

    filtered_products, closest_products = search_products(
        product=input_data["product"],
        brand=input_data["brand"],
        budget=input_data["budget"]
    )

    return {
        "products": filtered_products,
        "closest_products": closest_products
    }


# =========================
# 2. PRICE LOOKUP TOOL
# =========================
def price_lookup_tool(input_data):
    """
    MCP tool for product price lookup.
    Uses the local search skill first and falls back to Gemini.
    """

    brand = input_data["brand"]
    product = input_data["product"]

    # Search local product database first
    products, closest_products = search_products(
        product=product,
        brand=brand
    )

    if products:
        item = products[0]
        return f"{item['name']} costs approximately ₹{item['price']:,}."

    # Fallback to Gemini if product not found
    prompt = f"""
You are ProductPilot AI.

Give the approximate price of the following product.

Brand: {brand}
Product: {product}

Keep the answer short.
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# =========================
# 3. COMPARISON TOOL
# =========================
def comparison_tool(input_data):
    """
    MCP tool for comparing products using Gemini.
    """

    products = input_data["products"]

    prompt = f"""
You are ProductPilot AI.

Compare the following products:

{products}

Create a comparison table.

Finally recommend the best option and explain why.

Keep the response concise.
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text


# =========================
# MCP TOOL REGISTRY
# =========================
def get_tools():
    return {
        "search_products": search_products_tool,
        "price_lookup": price_lookup_tool,
        "comparison": comparison_tool
    }
