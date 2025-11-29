from langgraph.graph import StateGraph, START, END
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from typing import TypedDict
import os
import asyncio


class State(TypedDict):
    message: str

async def agent_node(state: State) -> State:
    server = StdioServerParameters(
        command = "npx",
        args = ["-y", "@modelcontextprotocol/server-github"],
        env = {**os.environ}
    )
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            tools = await session.list_tools()
            all_tools = [tool.name for tool in tools.tools]

            response = f"Connected to Github MCP and getting its all tools with list_tools, here are result: {all_tools}"
    return {"message": response}


workflow = StateGraph(State)
workflow.add_node("agent_node", agent_node)
workflow.add_edge(START, "agent_node")
workflow.add_edge("agent_node", END)
agent = workflow.compile()

async def main():
    result = await agent.ainvoke({"message": "responding....."})
    print(result["message"])

if __name__ == "__main__":
    asyncio.run(main())


