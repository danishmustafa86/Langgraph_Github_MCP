# simple agent with github mcp server using one node from its tools

from langgraph.graph import StateGraph, START, END
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from typing import TypedDict
import os
import asyncio

# now we are create agent state class
class State(TypedDict):
    message:str


async def agent_node(state:State) -> State:
    """Single node that uses github mcp server"""
    server = StdioServerParameters(
        command= "npx",
        args = [ "-y", "@modelcontextprotocol/server-github"],
        env = {**os.environ}
    )
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:

            session.initialize()
            # lets get all github available tools
            tools = await session.list_tools()
            result_tools = [tool.name for tool in tools.tools]
            response = f"Connected to github mcp server and available tools are: {result_tools}"
            
            return {"message": response}

async def main():
    workflow = StateGraph(State)
    workflow.add_node("agent", agent_node)
    workflow.add_edge(START, "agent")
    workflow.add_edge("agent", END)

    agent = workflow.compile()

    result = await agent.ainvoke({"message": "Starting..."})
    print(result["message"])

if  __name__ == "__main__":
    asyncio.run(main())
