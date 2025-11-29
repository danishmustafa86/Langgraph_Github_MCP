"""
Minimal Agent with MCP - Filesystem Server
Only ~30 lines of code!
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio


class State(TypedDict):
    result: str


async def process(state: State) -> State:
    """Single node with MCP"""
    
    # MCP Server setup (Filesystem example)
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-filesystem", "."]
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Get available tools
            tools = await session.list_tools()
            tool_names = [tool.name for tool in tools.tools]
            
            result = f"✅ MCP Connected!\n"
            result += f"📦 Tools Available: {len(tools.tools)}\n"
            result += f"🔧 Tool Names: {', '.join(tool_names)}"
            
            return {"result": result}


# Build agent
graph = StateGraph(State)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)
agent = graph.compile()

# Run
if __name__ == "__main__":
    result = asyncio.run(agent.ainvoke({"result": ""}))
    print(result["result"])

