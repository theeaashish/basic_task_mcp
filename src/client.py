import asyncio

from fastmcp import Client

client = Client("http://127.0.0.1:8000/mcp")


async def get_tools_from_server():
    async with client:
        tools = await client.list_tools()

        print("Tools available on the server:")

        for tool in tools:
            print(f"- {tool.name}: {tool.description}")

    return tools


async def create_task_using_mcp():
    async with client:
        result = await client.call_tool(
            "create_task",
            {
                "title": "Task 2",
                "description": "Description for Task 2",
                "priority": "high",
            },
        )

        print("Task created:", result.data)

    return result.data


async def updated_task_status_using_mcp(task_id: str, status: str):
    async with client:
        result = await client.call_tool(
            "update_task_status",
            {
                "task_id": task_id,
                "status": status,
            },
        )

        print("Task status updated:", result.data)

    return result.data


async def list_tasks_using_mcp():
    async with client:
        result = await client.call_tool("list_all_tasks")

        print("All tasks:", result.data)

    return result.data


if __name__ == "__main__":
    asyncio.run(list_tasks_using_mcp())
