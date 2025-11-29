# GitHub MCP Guide

Complete guide to using GitHub MCP (Model Context Protocol) with your agent.

---

## 🎯 What is GitHub MCP?

GitHub MCP is an official MCP server that lets your AI agent interact with GitHub:
- 🔍 Search repositories
- 📄 Read files from repos
- 🌿 List branches
- 🐛 Get issues and PRs
- 👤 Check user profiles
- ⭐ And much more!

---

## 📦 Installation

GitHub MCP server runs via npm (no installation needed - it auto-installs):

```bash
npx -y @modelcontextprotocol/server-github
```

---

## 🔑 Setup (Optional but Recommended)

### Why You Need a GitHub Token

- **Without token**: Limited to 60 API requests per hour
- **With token**: 5,000 requests per hour + access to private repos

### How to Get a GitHub Token

1. Go to: https://github.com/settings/tokens
2. Click "Generate new token" → "Generate new token (classic)"
3. Give it a name: "MCP Agent"
4. Select scopes:
   - ✅ `repo` (for private repo access)
   - ✅ `read:org` (for organization data)
   - ✅ `user` (for user data)
5. Click "Generate token"
6. **Copy the token immediately** (you won't see it again!)

### Set the Token in Windows PowerShell

```powershell
# Temporary (current session only)
$env:GITHUB_TOKEN="your_github_token_here"

# Or add to your .env file
echo 'GITHUB_TOKEN=your_github_token_here' >> .env
```

### Set the Token in Linux/Mac

```bash
# Temporary (current session only)
export GITHUB_TOKEN="your_github_token_here"

# Or add to your .env file
echo 'GITHUB_TOKEN=your_github_token_here' >> .env
```

---

## 🔧 Available GitHub MCP Tools

| Tool | Description | Arguments |
|------|-------------|-----------|
| `search_repositories` | Search for repos | query, page, perPage |
| `get_file_contents` | Read file from repo | owner, repo, path, ref |
| `create_or_update_file` | Write file to repo | owner, repo, path, content, message |
| `push_files` | Push multiple files | owner, repo, files[], message |
| `create_repository` | Create new repo | name, description, private |
| `get_issue` | Get issue details | owner, repo, issue_number |
| `create_issue` | Create new issue | owner, repo, title, body |
| `update_issue` | Update existing issue | owner, repo, issue_number, title, body |
| `list_issues` | List repo issues | owner, repo, state, page |
| `list_commits` | Get commit history | owner, repo, page, perPage |
| `create_pull_request` | Create PR | owner, repo, title, body, head, base |
| `list_branches` | List repo branches | owner, repo, page |
| `create_branch` | Create new branch | owner, repo, branch, from_branch |
| `fork_repository` | Fork a repo | owner, repo |

---

## 💻 Code Examples

### 1. Simple Search (Minimal Code)

```python
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio
import os

async def search_repos(query: str):
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            result = await session.call_tool(
                "search_repositories",
                arguments={"query": query, "page": 1, "perPage": 5}
            )
            
            print(result.content[0].text)

asyncio.run(search_repos("python machine learning"))
```

### 2. Read File from Repository

```python
async def read_file(owner: str, repo: str, path: str):
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            result = await session.call_tool(
                "get_file_contents",
                arguments={
                    "owner": owner,
                    "repo": repo,
                    "path": path
                }
            )
            
            print(result.content[0].text)

# Example: Read React's README
asyncio.run(read_file("facebook", "react", "README.md"))
```

### 3. List Repository Issues

```python
async def get_issues(owner: str, repo: str):
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-github"],
        env={**os.environ}
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            result = await session.call_tool(
                "list_issues",
                arguments={
                    "owner": owner,
                    "repo": repo,
                    "state": "open"
                }
            )
            
            print(result.content[0].text)

asyncio.run(get_issues("microsoft", "vscode"))
```

---

## 🚀 Running the Examples

### Simple Example (No Token Needed)

```bash
python simple_github_example.py
```

### Full Example (Token Recommended)

```bash
# Set token first
$env:GITHUB_TOKEN="your_token_here"

# Run
python github_mcp_agent.py
```

---

## 🔍 Search Query Syntax

GitHub uses powerful search syntax:

| Query | Description |
|-------|-------------|
| `python` | Repos with "python" |
| `stars:>1000` | Repos with 1000+ stars |
| `language:Python` | Python repos only |
| `machine learning` | Repos about ML |
| `user:facebook` | Repos from Facebook |
| `created:>2023-01-01` | Created after date |
| `pushed:>2024-01-01` | Active repos |
| `topic:ai` | Repos tagged with AI |

### Combined Examples

```python
# Popular Python repos
"language:Python stars:>5000"

# Recent AI projects
"topic:artificial-intelligence created:>2024-01-01"

# React projects with TypeScript
"react language:TypeScript stars:>100"

# Microsoft's Python repos
"user:microsoft language:Python"
```

---

## 📊 Complete Working Example

See these files:
- **`simple_github_example.py`** - Minimal search example (~60 lines)
- **`github_mcp_agent.py`** - Full-featured agent (~200 lines)

---

## 🐛 Troubleshooting

### Error: "Rate limit exceeded"
**Solution**: Set up a GitHub token (see Setup section above)

### Error: "Resource not found"
**Solution**: Check owner/repo names are correct and public

### Error: "Bad credentials"
**Solution**: Verify your GITHUB_TOKEN is set correctly

### Error: "Connection timeout"
**Solution**: Check your internet connection

---

## 💡 Use Cases

### 1. **Code Research Agent**
Search for implementations, read source code, analyze patterns

### 2. **Issue Tracking Bot**
Monitor issues, create reports, auto-respond to issues

### 3. **Documentation Agent**
Read README files, extract documentation, summarize projects

### 4. **Repository Analysis**
Analyze commits, branches, activity, contributors

### 5. **Code Learning Assistant**
Find examples, read code, explain implementations

---

## 🎓 LangGraph Integration

Your agent can now:

```python
# Define state with GitHub context
class AgentState(TypedDict):
    user_query: str
    github_results: list
    analysis: str

# Node 1: Search GitHub
async def search_node(state):
    # Use GitHub MCP to search
    ...

# Node 2: Analyze Results
async def analyze_node(state):
    # Process GitHub data
    ...

# Build graph
workflow = StateGraph(AgentState)
workflow.add_node("search", search_node)
workflow.add_node("analyze", analyze_node)
workflow.add_edge(START, "search")
workflow.add_edge("search", "analyze")
workflow.add_edge("analyze", END)
```

---

## 📚 Resources

- [GitHub API Documentation](https://docs.github.com/en/rest)
- [GitHub Search Syntax](https://docs.github.com/en/search-github/searching-on-github)
- [MCP GitHub Server](https://github.com/modelcontextprotocol/servers/tree/main/src/github)

---

## ✅ Quick Test

Test if it's working:

```bash
python simple_github_example.py
```

Expected output:
```
🔍 Search: 'python langchain stars:>1000'

Repository results...
```

---

**Ready to use GitHub MCP! 🎉**

Start with `simple_github_example.py` and explore from there!

