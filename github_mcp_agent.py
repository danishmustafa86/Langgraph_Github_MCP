"""
GitHub MCP Agent - Real Examples
Shows how to use GitHub MCP tools to interact with repositories
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict, List
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import os


class GitHubState(TypedDict):
    action: str  # What to do: "list_tools", "search_repos", "get_file", "create_issue"
    query: str   # Query or repository info
    result: str  # Result of the operation



async def github_agent(state: GitHubState) -> GitHubState:
    """Agent that uses GitHub MCP tools"""
    
    action = state["action"]
    query = state.get("query", "")
    
    # Setup GitHub MCP server
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={
            **os.environ,
            "GITHUB_PERSONAL_ACCESS_TOKEN": os.getenv("GITHUB_TOKEN", "")
        }
    )
    
    try:
        async with stdio_client(server) as (read, write):
            async with ClientSession(read, write) as session:
                await session.initialize()
                
                # List available tools
                if action == "list_tools":
                    tools = await session.list_tools()
                    tool_list = "\n".join([f"  - {tool.name}: {tool.description}" 
                                          for tool in tools.tools])
                    result = f"🔧 GitHub MCP Tools:\n{tool_list}"
                
                # Search for repositories
                elif action == "search_repos":
                    tools = await session.list_tools()
                    
                    # Call the search_repositories tool
                    search_result = await session.call_tool(
                        "search_repositories",
                        arguments={"query": query, "page": 1, "perPage": 5}
                    )
                    
                    result = f"🔍 Search Results for '{query}':\n{search_result.content[0].text}"
                
                # Get repository file contents
                elif action == "get_file":
                    # query format: "owner/repo/path/to/file"
                    parts = query.split("/", 2)
                    if len(parts) >= 2:
                        owner, repo = parts[0], parts[1]
                        path = parts[2] if len(parts) > 2 else "README.md"
                        
                        file_result = await session.call_tool(
                            "get_file_contents",
                            arguments={"owner": owner, "repo": repo, "path": path}
                        )
                        
                        result = f"📄 File Content from {query}:\n{file_result.content[0].text[:500]}..."
                    else:
                        result = "❌ Invalid format. Use: owner/repo/path"
                
                # List repository branches
                elif action == "list_branches":
                    # query format: "owner/repo"
                    parts = query.split("/")
                    if len(parts) == 2:
                        owner, repo = parts[0], parts[1]
                        
                        branches_result = await session.call_tool(
                            "list_branches",
                            arguments={"owner": owner, "repo": repo}
                        )
                        
                        result = f"🌿 Branches in {query}:\n{branches_result.content[0].text}"
                    else:
                        result = "❌ Invalid format. Use: owner/repo"
                
                # Get repository issues
                elif action == "list_issues":
                    parts = query.split("/")
                    if len(parts) == 2:
                        owner, repo = parts[0], parts[1]
                        
                        issues_result = await session.call_tool(
                            "list_issues",
                            arguments={"owner": owner, "repo": repo, "state": "open"}
                        )
                        
                        result = f"🐛 Open Issues in {query}:\n{issues_result.content[0].text}"
                    else:
                        result = "❌ Invalid format. Use: owner/repo"
                
                else:
                    result = f"❌ Unknown action: {action}"
                
                return {
                    "action": action,
                    "query": query,
                    "result": result
                }
    
    except Exception as e:
        return {
            "action": action,
            "query": query,
            "result": f"❌ Error: {str(e)}"
        }


# Build the agent
graph = StateGraph(GitHubState)
graph.add_node("github", github_agent)
graph.add_edge(START, "github")
graph.add_edge("github", END)
agent = graph.compile()


# Example usage functions
async def list_github_tools():
    """List all available GitHub MCP tools"""
    result = await agent.ainvoke({
        "action": "list_tools",
        "query": "",
        "result": ""
    })
    print(result["result"])
    print("\n" + "="*60 + "\n")


async def search_repositories(query: str):
    """Search for repositories on GitHub"""
    result = await agent.ainvoke({
        "action": "search_repos",
        "query": query,
        "result": ""
    })
    print(result["result"])
    print("\n" + "="*60 + "\n")


async def get_file_contents(repo_path: str):
    """Get file contents from a repository
    
    Args:
        repo_path: Format "owner/repo/path/to/file"
    """
    result = await agent.ainvoke({
        "action": "get_file",
        "query": repo_path,
        "result": ""
    })
    print(result["result"])
    print("\n" + "="*60 + "\n")


async def list_branches(repo: str):
    """List branches in a repository
    
    Args:
        repo: Format "owner/repo"
    """
    result = await agent.ainvoke({
        "action": "list_branches",
        "query": repo,
        "result": ""
    })
    print(result["result"])
    print("\n" + "="*60 + "\n")


async def list_issues(repo: str):
    """List open issues in a repository
    
    Args:
        repo: Format "owner/repo"
    """
    result = await agent.ainvoke({
        "action": "list_issues",
        "query": repo,
        "result": ""
    })
    print(result["result"])
    print("\n" + "="*60 + "\n")


# Main demo
async def main():
    print("🚀 GitHub MCP Agent Demo\n")
    print("="*60)
    
    # 1. List available tools
    # print("\n1️⃣ Listing GitHub MCP Tools...")
    # await list_github_tools()
    
    # # 2. Search for repositories
    # print("\n2️⃣ Searching for Python repositories...")
    # await search_repositories("https://github.com/danishmustafa86")
    
    # # 3. Get file contents (example with a popular repo)
    # print("\n3️⃣ Getting README from microsoft/vscode...")
    # await get_file_contents("microsoft/vscode/README.md")
    
    # # 4. List branches
    # print("\n4️⃣ Listing branches in facebook/react...")
    # await list_branches("facebook/react")
    
    # # 5. List issues
    print("\n5️⃣ Listing open issues in openai/gpt-3...")
    await list_issues("openai/openai-python")
    
    print("\n✅ Demo Complete!")


if __name__ == "__main__":
    # Note: For full functionality, set GITHUB_TOKEN environment variable
    # export GITHUB_TOKEN=your_github_token  (Linux/Mac)
    # $env:GITHUB_TOKEN="your_github_token"  (PowerShell)
    
    asyncio.run(main())

