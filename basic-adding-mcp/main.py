from fastmcp import FastMCP
from random import randint
from typing import List

app = FastMCP("Adding MCP")

@app.tool()
def adding_numbers(a: int, b: int) -> int:
    """Add two numbers a and b."""
    return a + b

if __name__ == "__main__":
    app.run()