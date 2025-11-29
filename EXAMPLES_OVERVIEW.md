# Examples Overview

Quick reference for all example files in this project.

---

## 🎯 By Complexity Level

### Level 1: Beginner (Start Here!)

#### 1. **minimal_agent.py** ⭐ EASIEST
- **Lines:** ~50
- **MCP Server:** Filesystem
- **What it does:** Lists available filesystem tools
- **Requirements:** Just `pip install mcp langgraph`
- **Run:** `python minimal_agent.py`

**Best for:** Understanding basic MCP structure

---

#### 2. **simple_github_example.py** 
- **Lines:** ~70
- **MCP Server:** GitHub
- **What it does:** Searches GitHub repositories
- **Requirements:** `pip install mcp langgraph`
- **Run:** `python simple_github_example.py`

**Best for:** First GitHub MCP experience

---

### Level 2: Intermediate

#### 3. **github_mcp_agent.py**
- **Lines:** ~240
- **MCP Server:** GitHub
- **What it does:** 
  - ✅ Search repositories
  - ✅ Read file contents
  - ✅ List branches
  - ✅ Get issues
  - ✅ Multiple operations demo
- **Requirements:** GitHub token (optional but recommended)
- **Run:** `python github_mcp_agent.py`

**Best for:** Learning all GitHub MCP tools

---

#### 4. **github_repo_analyzer.py**
- **Lines:** ~200
- **MCP Server:** GitHub
- **What it does:** Complete repository analysis with 5 nodes
- **Requirements:** GitHub token recommended
- **Run:** `python github_repo_analyzer.py`

**Best for:** Multi-node agent pattern

---

### Level 3: Advanced

#### 5. **simple_mcp_agent.py**
- **Lines:** ~130
- **MCP Server:** Mock (simulated)
- **What it does:** Full agent with LLM integration
- **Requirements:** OpenAI API key
- **Run:** `python simple_mcp_agent.py`

**Best for:** LLM + MCP integration

---

## 📊 Feature Comparison

| File | MCP Server | Nodes | API Key | Complexity |
|------|-----------|-------|---------|-----------|
| minimal_agent.py | Filesystem | 1 | None | ⭐ |
| simple_github_example.py | GitHub | 1 | Optional | ⭐⭐ |
| simple_agent_mcp.py | GitHub | 1 | Optional | ⭐⭐ |
| github_mcp_agent.py | GitHub | 1 | Optional | ⭐⭐⭐ |
| github_repo_analyzer.py | GitHub | 5 | Optional | ⭐⭐⭐⭐ |
| simple_mcp_agent.py | Mock | 1 | Required | ⭐⭐⭐⭐ |

---

## 🎓 Learning Path

### Path 1: MCP Fundamentals
1. Read `MCP_DOCUMENTATION.md`
2. Run `minimal_agent.py`
3. Study the code
4. Modify to list different directories

### Path 2: GitHub Integration
1. Read `GITHUB_MCP_GUIDE.md`
2. Run `simple_github_example.py`
3. Get a GitHub token
4. Run `github_mcp_agent.py`
5. Try `github_repo_analyzer.py`

### Path 3: LLM + MCP
1. Complete Path 1 or 2
2. Get OpenAI API key
3. Run `simple_mcp_agent.py`
4. Build your own agent!

---

## 🚀 Quick Start Commands

```bash
# 1. Install dependencies
pip install mcp langgraph

# 2. Run simplest example
python minimal_agent.py

# 3. Try GitHub search
python simple_github_example.py

# 4. Set GitHub token (optional)
$env:GITHUB_TOKEN="your_token"

# 5. Run full GitHub agent
python github_mcp_agent.py

# 6. Analyze a repository
python github_repo_analyzer.py
```

---

## 📝 Code Snippets by Use Case

### Just List Tools
```python
from minimal_agent.py import process
# Shows all available tools from an MCP server
```

### Search GitHub
```python
from simple_github_example.py import search_github
# Simple repository search
```

### Read GitHub Files
```python
from github_mcp_agent.py import get_file_contents
# Read any file from any public repo
```

### Multi-Node Analysis
```python
from github_repo_analyzer.py import create_analyzer
# Complex multi-step agent
```

---

## 🔧 Customization Tips

### Change MCP Server

In any file, find this section:
```python
server = StdioServerParameters(
    command="npx",
    args=["-y", "@modelcontextprotocol/server-filesystem", "."]
)
```

Replace with:
```python
# GitHub
args=["-y", "@modelcontextprotocol/server-github"]

# PostgreSQL
args=["-y", "@modelcontextprotocol/server-postgres", "connection_string"]
```

### Add More Nodes

In `github_repo_analyzer.py`, see how to:
1. Create node functions
2. Add them to workflow
3. Define the flow with edges

### Integrate LLM

See `simple_mcp_agent.py` for:
1. ChatOpenAI setup
2. Prompt templates
3. LLM + MCP coordination

---

## 🎯 Example Outputs

### minimal_agent.py
```
✅ MCP Connected!
📦 Tools Available: 14
🔧 Tool Names: read_file, write_file, list_directory, ...
```

### simple_github_example.py
```
🔍 Search: 'python langchain stars:>1000'

Repository: langchain-ai/langchain
⭐ Stars: 50000+
Description: Building applications with LLMs...
```

### github_repo_analyzer.py
```
╔══════════════════════════════════════════════════════════════╗
║          GitHub Repository Analysis Report                    ║
╚══════════════════════════════════════════════════════════════╝

📦 Repository: facebook/react
📄 README Preview: React is a JavaScript library...
🌿 Branches: main, dev, experimental
🐛 Issues: 100 open issues
📝 Recent Commits: Last 5 commits listed...
```

---

## 💡 Tips for Success

1. **Start Simple**: Begin with `minimal_agent.py`
2. **Read Comments**: All files are well-commented
3. **Experiment**: Modify queries and parameters
4. **Check Docs**: Refer to guide files when stuck
5. **Use Tokens**: Get better rate limits with API keys

---

## 🐛 Common Issues

### "ModuleNotFoundError: No module named 'mcp'"
**Solution:** `pip install mcp`

### "Rate limit exceeded" (GitHub)
**Solution:** Get and set GITHUB_TOKEN

### "Connection timeout"
**Solution:** Check internet connection, try again

### "Method not found"
**Solution:** Not all MCP servers support all methods

---

## 📚 Related Documentation

- **MCP_DOCUMENTATION.md** - Complete MCP guide
- **GITHUB_MCP_GUIDE.md** - GitHub-specific guide
- **QUICK_START.md** - Quick reference
- **README.md** - Project overview

---

## ✅ Next Steps

1. ✅ Choose an example from above
2. ✅ Run it
3. ✅ Read the code
4. ✅ Modify it
5. ✅ Build your own agent!

---

**Happy Coding! 🎉**

Need help? Check the documentation files or read the code comments!

