# MCP Agent Project

A simple AI agent implementation using **MCP (Model Context Protocol)** with **LangGraph** and a single-node architecture.

## 📚 Documentation

- **[MCP_DOCUMENTATION.md](./MCP_DOCUMENTATION.md)** - Complete guide to MCP and implementation details

## 🚀 Quick Start (Minimal - No API Key Needed!)

### 1. Install (Just 2 packages!)

```bash
pip install mcp langgraph
```

### 2. Run the Minimal Agent

```bash
python minimal_agent.py
```

That's it! ✅

---

## 🚀 Full Setup (With OpenAI)

### 1. Install All Dependencies

```bash
pip install -r requirements.txt
```

### 2. Set Up Environment Variables

Create a `.env` file in the project root:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

### 3. Run the Full Agent

```bash
python simple_mcp_agent.py
```

## 📁 Project Structure

```
interview/
├── minimal_agent.py            # ⭐ START HERE! Minimal MCP agent (~40 lines)
├── simple_github_example.py    # Simple GitHub search (~60 lines)
├── github_mcp_agent.py         # Full GitHub MCP features (~200 lines)
├── simple_agent_mcp.py         # Simple agent with GitHub MCP (~50 lines)
├── simple_mcp_agent.py         # Full example with OpenAI (~130 lines)
├── agent.py                    # Your original agent (work in progress)
├── QUICK_START.md             # Quick reference guide
├── GITHUB_MCP_GUIDE.md        # Complete GitHub MCP guide
├── MCP_DOCUMENTATION.md        # Complete MCP documentation
├── requirements.txt            # Python dependencies
├── env.example                # Environment template
└── README.md                  # This file
```

**Recommended Learning Path:**
1. ⭐ Start with `minimal_agent.py` (filesystem example)
2. 🔍 Try `simple_github_example.py` (search GitHub)
3. 🚀 Explore `github_mcp_agent.py` (full GitHub features)
4. 📚 Check `GITHUB_MCP_GUIDE.md` for GitHub setup
5. 📖 Read `MCP_DOCUMENTATION.md` for deep dive

## 🔧 Best Library for MCP

**Answer: `mcp` (Official Python SDK)**

```bash
pip install mcp
```

### Why?
- ✅ Official support from Anthropic
- ✅ Full protocol implementation
- ✅ Async/await support
- ✅ Well documented
- ✅ Active development

## 🎯 What You'll Learn

1. **MCP Basics** - Understanding Model Context Protocol
2. **Single-Node Agent** - Creating a simple agent with one processing node
3. **LangGraph Integration** - Using state graphs with MCP
4. **Tool Management** - Working with MCP tools and resources

## 📖 Key Concepts

### MCP (Model Context Protocol)
A standardized protocol for connecting AI applications to external data sources and tools.

### Single-Node Agent
An agent with one processing node that:
- Receives user input
- Processes it using MCP tools/resources
- Returns a response

### Architecture
```
START → [Process Node with MCP] → END
```

---

## 🐙 GitHub MCP Examples

### Quick Start (No Token Needed)

```bash
python simple_github_example.py
```

**What it does:**
- Searches GitHub repositories
- Shows top results
- No authentication needed (rate-limited)

### Full GitHub Agent (Token Recommended)

```bash
# 1. Get GitHub token from https://github.com/settings/tokens
# 2. Set it in PowerShell
$env:GITHUB_TOKEN="your_token_here"

# 3. Run full example
python github_mcp_agent.py
```

**What it does:**
- ✅ Search repositories
- ✅ Read files from repos
- ✅ List branches
- ✅ Get issues
- ✅ And much more!

**See `GITHUB_MCP_GUIDE.md` for complete documentation!**

## 🛠️ Next Steps

1. **Review Documentation**: Read `MCP_DOCUMENTATION.md`
2. **Run Example**: Execute `simple_mcp_agent.py`
3. **Customize**: Modify the agent for your use case
4. **Add MCP Server**: Connect to real MCP servers
5. **Extend**: Add more nodes if needed

## 📦 Available MCP Servers

- **Filesystem**: `@modelcontextprotocol/server-filesystem`
- **GitHub**: `@modelcontextprotocol/server-github`
- **PostgreSQL**: `@modelcontextprotocol/server-postgres`
- **Google Drive**: `@modelcontextprotocol/server-gdrive`

## 🔗 Resources

- [MCP Official Site](https://modelcontextprotocol.io)
- [LangGraph Docs](https://langchain-ai.github.io/langgraph/)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## 💡 Tips

- Start simple with the single-node agent
- Test with mock data before connecting real MCP servers
- Use async/await for all MCP operations
- Check the documentation for advanced patterns

## 📝 License

This is a learning project. Feel free to modify and use as needed.

---

**Happy Coding! 🎉**

