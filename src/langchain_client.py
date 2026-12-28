import asyncio
from uuid import uuid4

from dotenv import load_dotenv
from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver

load_dotenv()

llm = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature=0,
)

checkpointer = InMemorySaver()


mcp_adapter = MCPAdapter("http://127.0.0.1:8000/mcp")


async def main():
    async with mcp_adapter:
        tools = await mcp_adapter.list_tools()

        agent = create_agent(
            model=llm,
            tools=tools,
            system_prompt="You are a helpful assistant that manages tasks.",
            checkpointer=checkpointer,
        )

        config = {"configurable": {"thread_id": str(uuid4())}}

        human_question = "Can you help me?"

        while human_question.lower() not in ["exit", "quit"]:
            print("Agent response: ")

            response = await agent.ainvoke(
                {"messages": [HumanMessage(content=human_question)]},
                config=config,
            )

            print("Agent response:", response["messages"][-1].text)

            human_question = input("Ask another question (or type 'exit' to quit): ")


if __name__ == "__main__":
    asyncio.run(main())
