from mcp.server.fastmcp import FastMCP

mcp = FastMCP()

@mcp.tool()
async def get_weather(location: str) -> str:
    """Get weather for location"""
    return "It is always sunny in Pune"

if __name__ == "__main__":
    mcp.run(transport="sse")