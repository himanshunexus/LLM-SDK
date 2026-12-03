"""A minimal stdio MCP server used by the final lesson."""

from mcp.server.fastmcp import FastMCP

server = FastMCP("lesson-calculator")


@server.tool()
def add(a: float, b: float) -> dict[str, float]:
    """Add two numbers and return their sum."""
    return {"sum": a + b}


if __name__ == "__main__":
    server.run()
