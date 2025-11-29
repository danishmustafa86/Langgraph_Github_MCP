"""
Super Simple Agent with MCP - Minimal Code
Just one node with GitHub MCP server
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio


class State(TypedDict):
    message: str



async def agent_node(state: State) -> State:
    """Single node that uses MCP GitHub server"""
    
    # Connect to GitHub MCP server
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"]
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            # Initialize MCP connection
            await session.initialize()
            
            # Get available tools from GitHub server
            tools = await session.list_tools()
            tool_names = [tool.name for tool in tools.tools]
            
            response = f"Connected to GitHub MCP! Available tools: {', '.join(tool_names)}"
            
    return {"message": response}


# Create agent with one node
workflow = StateGraph(State)
workflow.add_node("agent", agent_node)
workflow.add_edge(START, "agent")
workflow.add_edge("agent", END)
agent = workflow.compile()


# Run it
async def main():
    result = await agent.ainvoke({"message": "Starting..."})
    print(result["message"])


if __name__ == "__main__":
    asyncio.run(main())

