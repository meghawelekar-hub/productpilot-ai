from dotenv import load_dotenv
from product_mcp.server import run_tool

load_dotenv()


def handle_request(brand, product):
    """
    Price Agent:
    Delegates pricing logic to MCP tool.
    """

    # ✅ STEP 1: CALL MCP TOOL
    result = run_tool(
    "price_lookup",
    {
        "brand": brand,
        "product": product
    }
)

    if isinstance(result, dict) and "error" in result:
        return result["error"]

    return result