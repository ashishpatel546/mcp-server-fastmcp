from mcp.server.fastmcp import FastMCP

mcp = FastMCP('Weather')

@mcp.tool()
def get_weather(city: str) -> str:
    """Fetches the current weather for a given city."""
    # This is a placeholder implementation.
    # In a real application, you would fetch data from a weather API.
    return f"The current weather in {city} is sunny with a temperature of 25°C."


if __name__ == "__main__":
    # the transport = 'streamable-http' allows the server to run in a web environment
    # Use streamable HTTP for communication
    mcp.run(transport="streamable-http")