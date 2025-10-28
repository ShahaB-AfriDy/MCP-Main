from fastmcp import FastMCP
from typing import List

# Initialize the FastMCP app
app = FastMCP("Todo List MCP")

# In-memory task list
todos: List[str] = []


@app.tool()
def add_task(task: str) -> str:
    """Add a new task to the todo list."""
    todos.append(task)
    return f"Task added: {task}"


@app.tool()
def list_tasks() -> str:
    """List all current tasks."""
    if not todos:
        return "No tasks yet. Use add_task() to add one."
    task_list = "\n".join([f"{i+1}. {t}" for i, t in enumerate(todos)])
    return f"Current tasks:\n{task_list}"


@app.tool()
def remove_task(index: int) -> str:
    """Remove a task by its index (starting from 1)."""
    if 0 <= index - 1 < len(todos):
        removed = todos.pop(index - 1)
        return f"Removed task: {removed}"
    return "Invalid index. Use list_tasks() to see task numbers."


@app.tool()
def clear_tasks() -> str:
    """Clear all tasks from the list."""
    todos.clear()
    return "All tasks cleared."


if __name__ == "__main__":
    app.run()






#############################################


# from fastmcp import FastMCP
# from random import randint
# from typing import List

# app = FastMCP("Todo List MCP")

# @app.tool()
# def adding_numbers(a: int, b: int) -> int:
#     """Add two numbers a and b."""
#     return a + b

# @app.tool()
# def rolling_dice(number_time: int = 1) -> List[int]:
#     """Roll a dice 'number_time' times and return the results."""
#     return [randint(1, 6) for _ in range(number_time)]

# if __name__ == "__main__":
#     app.run()






