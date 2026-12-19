# Simple MCP Server

A minimal Model Context Protocol (MCP) server built with `FastMCP`.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## Run & Inspect Locally

```bash
# Run with stdio transport
python server.py

# Or test interactively with the MCP Inspector
mcp dev server.py
```

## Tools Included
- `add(a, b)`: Adds two numbers.
- `text_stats(text)`: Returns character, word, and line counts.

## Resources Included
- `greeting://{name}`: Returns a greeting string.
