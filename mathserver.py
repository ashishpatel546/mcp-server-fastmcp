from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Adds two integers."""
    return a + b


@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiplies two integers."""
    return a * b


# the trasport = 'stdio' allows the server to run in a terminal
# Use standard input/output (stdin/stdout) for communication
if __name__ == "__main__":
    mcp.run(transport="stdio")