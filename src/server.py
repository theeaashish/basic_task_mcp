from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP

from database.db import save_task

mcp = FastMCP("Mcp Server")


@mcp.tool(name="create_task", description="Create a new task")
def create_task(
    title: str, description: str, priority: Literal["low", "medium", "high"] = "medium"
) -> dict:
    """ "This tool creates a new task with the given title, description, and priority."""

    task_id = str(uuid4())

    task = {
        "task_id": task_id,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "todo",
    }

    save_task(task)

    return task


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )
