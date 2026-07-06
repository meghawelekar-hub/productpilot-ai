from google import genai
import os
from dotenv import load_dotenv
from product_mcp.server import run_tool

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def handle_request(brands, product, budget, features):
    """
    Comparison Agent:
    Uses MCP tools to retrieve products and Gemini to compare them.
    """

    all_products = []
    all_closest_products = []

    for brand in brands:

        result = run_tool(
            "search_products",
            {
                "product": product,
                "brand": brand,
                "budget": budget
            }
        )

        if "error" in result:
            return result["error"]

        all_products.extend(result.get("products", []))
        all_closest_products.extend(result.get("closest_products", []))

    # If no products matched the budget, compare closest matches instead
    products_to_compare = (
        all_products if all_products else all_closest_products
    )

    prompt = f"""
You are ProductPilot AI.

User Budget:
{budget}

Requested Features:
{features}

Products to Compare:

{products_to_compare}

Create a comparison table.

Highlight:
- Price
- Processor
- Camera
- Battery
- Display
- Charging
- Gaming

Finally recommend the best option and explain why.

Keep the response concise.
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text