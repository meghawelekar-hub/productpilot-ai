from google import genai
from dotenv import load_dotenv
from product_mcp.server import run_tool
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)


def handle_request(product, brand, budget, features):
    """
    Search Agent:
    Uses MCP tool instead of direct skill call.
    """

    # ✅ STEP 1: CALL MCP TOOL (NOT skill directly)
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

    products = result.get("products", [])
    closest_products = result.get("closest_products", [])

    # ✅ STEP 2: ONLY reasoning with Gemini
    prompt = f"""
You are ProductPilot AI.

User Budget:
{budget}

Exact Matches:
{products}

Closest Matches:
{closest_products}

User Requested Features:
{features}

Instructions:
- If no exact matches exist, clearly explain WHY.
- Mention whether closest product exceeds budget.
- Recommend best option with reasons.
- Keep response concise and friendly.
"""

    response = client.models.generate_content(
        model="models/gemini-2.5-flash",
        contents=prompt
    )

    return response.text