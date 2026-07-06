from .tools import get_tools

tools = get_tools()


def run_tool(tool_name, input_data):
    """
    Execute a registered MCP tool.
    """
    if tool_name not in tools:
        raise ValueError(f"Tool '{tool_name}' not found.")

    return tools[tool_name](input_data)

