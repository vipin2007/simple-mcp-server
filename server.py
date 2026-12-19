from mcp.server.fastmcp import FastMCP

mcp = FastMCP("simple-mcp-server")


@mcp.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together."""
    return a + b


@mcp.tool()
def text_stats(text: str) -> dict[str, int]:
    """Return basic counts for a block of text."""
    return {
        "characters": len(text),
        "words": len(text.split()),
        "lines": len(text.splitlines()) if text else 0,
    }


@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Return a simple personalized greeting resource."""
    return f"Hello, {name}! Welcome to simple-mcp-server."


if __name__ == "__main__":
    mcp.run()
