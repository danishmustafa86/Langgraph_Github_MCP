"""
Simple GitHub MCP Example
Just search for repositories - minimal code!
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import os


class State(TypedDict):
    query: str
    result: str


async def search_github(state: State) -> State:
    """Search GitHub repositories using MCP"""
    
    # GitHub MCP Server setup
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}  # Pass environment variables (including GITHUB_TOKEN if set)
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Get the search_repositories tool
            result = await session.call_tool(
                "search_repositories",
                arguments={
                    "query": state["query"],
                    "page": 1,
                    "perPage": 5
                }
            )
            
            # Extract the text response
            repos_text = result.content[0].text if result.content else "No results"
            
            return {
                "query": state["query"],
                "result": f"🔍 Search: '{state['query']}'\n\n{repos_text}"
            }


# Build agent
graph = StateGraph(State)
graph.add_node("search", search_github)
graph.add_edge(START, "search")
graph.add_edge("search", END)
agent = graph.compile()


# Run examples
async def main():
    # Example 1: Search YOUR repositories
    result1 = await agent.ainvoke({
        "query": "user:danishmustafa86 fork:false",
        "result": ""
    })
    print(result1["result"])
    print("\n" + "="*60 + "\n")
    
    # Example 2: Search YOUR Python repos
    result2 = await agent.ainvoke({
        "query": "user:danishmustafa86 language:Python",
        "result": ""
    })
    print(result2["result"])


if __name__ == "__main__":
    print("🚀 Simple GitHub MCP Search\n")
    asyncio.run(main())

