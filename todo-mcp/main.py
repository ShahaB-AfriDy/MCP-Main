from fastmcp import FastMCP
from random import randint
from typing import List

app = FastMCP("Todo List MCP")

@app.tool()
def adding_numbers(a: int, b: int) -> int:
    """Add two numbers a and b."""
    return a + b

@app.tool()
def rolling_dice(number_time: int = 1) -> List[int]:
    """Roll a dice 'number_time' times and return the results."""
    return [randint(1, 6) for _ in range(number_time)]

if __name__ == "__main__":
    app.run()