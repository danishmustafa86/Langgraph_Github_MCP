"""
GitHub Repository Analyzer
Analyzes a GitHub repository using MCP tools
"""

from langgraph.graph import StateGraph, START, END
from typing import TypedDict
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import os


class AnalysisState(TypedDict):
    repo: str  # Format: "owner/repo"
    readme: str
    branches: str
    issues_count: str
    recent_commits: str
    summary: str


async def get_readme(state: AnalysisState) -> AnalysisState:
    """Node 1: Get repository README"""
    owner, repo = state["repo"].split("/")
    
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            try:
                result = await session.call_tool(
                    "get_file_contents",
                    arguments={"owner": owner, "repo": repo, "path": "README.md"}
                )
                readme = result.content[0].text[:500] + "..."
            except:
                readme = "No README found"
    
    return {**state, "readme": readme}


async def get_branches(state: AnalysisState) -> AnalysisState:
    """Node 2: Get repository branches"""
    owner, repo = state["repo"].split("/")
    
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            try:
                result = await session.call_tool(
                    "list_branches",
                    arguments={"owner": owner, "repo": repo}
                )
                branches = result.content[0].text
            except:
                branches = "Could not fetch branches"
    
    return {**state, "branches": branches}


async def get_issues(state: AnalysisState) -> AnalysisState:
    """Node 3: Get open issues count"""
    owner, repo = state["repo"].split("/")
    
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            try:
                result = await session.call_tool(
                    "list_issues",
                    arguments={"owner": owner, "repo": repo, "state": "open"}
                )
                issues = result.content[0].text
            except:
                issues = "Could not fetch issues"
    
    return {**state, "issues_count": issues}


async def get_commits(state: AnalysisState) -> AnalysisState:
    """Node 4: Get recent commits"""
    owner, repo = state["repo"].split("/")
    
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            try:
                result = await session.call_tool(
                    "list_commits",
                    arguments={"owner": owner, "repo": repo, "page": 1, "perPage": 5}
                )
                commits = result.content[0].text
            except:
                commits = "Could not fetch commits"
    
    return {**state, "recent_commits": commits}


async def create_summary(state: AnalysisState) -> AnalysisState:
    """Node 5: Create analysis summary"""
    summary = f"""
╔══════════════════════════════════════════════════════════════╗
║          GitHub Repository Analysis Report                    ║
╚══════════════════════════════════════════════════════════════╝

📦 Repository: {state['repo']}

📄 README Preview:
{state['readme']}

🌿 Branches:
{state['branches']}

🐛 Issues:
{state['issues_count']}

📝 Recent Commits:
{state['recent_commits']}

╔══════════════════════════════════════════════════════════════╗
║                     Analysis Complete                         ║
╚══════════════════════════════════════════════════════════════╝
"""
    return {**state, "summary": summary}


# Build multi-node agent
def create_analyzer():
    workflow = StateGraph(AnalysisState)
    
    # Add all nodes
    workflow.add_node("readme", get_readme)
    workflow.add_node("branches", get_branches)
    workflow.add_node("issues", get_issues)
    workflow.add_node("commits", get_commits)
    workflow.add_node("summary", create_summary)
    
    # Define flow
    workflow.add_edge(START, "readme")
    workflow.add_edge("readme", "branches")
    workflow.add_edge("branches", "issues")
    workflow.add_edge("issues", "commits")
    workflow.add_edge("commits", "summary")
    workflow.add_edge("summary", END)
    
    return workflow.compile()


async def analyze_repository(repo: str):
    """Analyze a GitHub repository
    
    Args:
        repo: Repository in format "owner/repo" (e.g., "facebook/react")
    """
    analyzer = create_analyzer()
    
    initial_state = {
        "repo": repo,
        "readme": "",
        "branches": "",
        "issues_count": "",
        "recent_commits": "",
        "summary": ""
    }
    
    print(f"🔍 Analyzing repository: {repo}")
    print("⏳ This may take a few seconds...\n")
    
    result = await analyzer.ainvoke(initial_state)
    print(result["summary"])


async def main():
    """Demo: Analyze popular repositories"""
    
    repos = [
        "facebook/react",      # Popular frontend library
        "microsoft/vscode",    # Popular editor
        "python/cpython"       # Python itself
    ]
    
    print("🚀 GitHub Repository Analyzer")
    print("="*60)
    
    # Let user choose or analyze first one
    repo_to_analyze = repos[0]  # Default to React
    
    # You can also take user input:
    # repo_to_analyze = input("Enter repo (owner/repo): ") or repos[0]
    
    await analyze_repository(repo_to_analyze)


if __name__ == "__main__":
    # Note: Set GITHUB_TOKEN for better rate limits
    # PowerShell: $env:GITHUB_TOKEN="your_token"
    
    asyncio.run(main())

