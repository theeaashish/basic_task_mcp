from typing import Literal
from uuid import uuid4

from fastmcp import FastMCP

from database.db import get_all_task, save_task, update_task_status_in_db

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


@mcp.tool(name="list_all_tasks", description="Get all tasks")
def list_all_tasks() -> list[dict]:
    """This tool retrieves all tasks from the database."""

    return get_all_task()


@mcp.tool(name="update_task_status", description="Update the status of a task")
def update_task_status(
    task_id: str, status: Literal["todo", "in_progress", "done"]
) -> dict:
    """This tool updates the status of a task with the given task_id."""

    return update_task_status_in_db(task_id, status)


if __name__ == "__main__":
    mcp.run(
        transport="http",
        host="127.0.0.1",
        port=8000,
    )
