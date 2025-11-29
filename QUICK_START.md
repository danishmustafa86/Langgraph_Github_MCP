# Quick Start - Minimal MCP Agent

## 🎯 Super Simple Setup (3 Steps!)

### Step 1: Install
```bash
pip install mcp langgraph
```

### Step 2: Run Minimal Agent
```bash
python minimal_agent.py
```

That's it! ✅

---

## 📦 Available Examples

### 1. **minimal_agent.py** (Simplest!)
- **~40 lines** of code
- Uses **Filesystem** MCP server
- Lists files in current directory
- **Best for learning!**

```bash
python minimal_agent.py
```

### 2. **simple_agent_mcp.py** 
- **~50 lines** of code
- Uses **GitHub** MCP server
- Shows GitHub tools
- Good example for API integration

```bash
python simple_agent_mcp.py
```

---

## 🔧 MCP Servers (Pick One)

### Filesystem (Easiest!)
```python
server = StdioServerParameters(
    command="npx",
    args=["-y", "@modelcontextprotocol/server-filesystem", "."]
)
```

### GitHub
```python
server = StdioServerParameters(
    command="npx",
    args=["-y", "@modelcontextprotocol/server-github"]
)
```

### PostgreSQL
```python
server = StdioServerParameters(
    command="npx",
    args=["-y", "@modelcontextprotocol/server-postgres", "postgresql://connection"]
)
```

### Google Drive
```python
server = StdioServerParameters(
    command="npx",
    args=["-y", "@modelcontextprotocol/server-gdrive"]
)
```

---

## 📝 Minimal Code Pattern

```python
from langgraph.graph import StateGraph, START, END
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import asyncio

# 1. Define state
class State(TypedDict):
    result: str

# 2. Create node with MCP
async def process(state: State) -> State:
    server = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-filesystem", "."]
    )
    
    async with stdio_client(server) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            # Use MCP tools here!
            return {"result": "Done!"}

# 3. Build graph
graph = StateGraph(State)
graph.add_node("process", process)
graph.add_edge(START, "process")
graph.add_edge("process", END)
agent = graph.compile()

# 4. Run
asyncio.run(agent.ainvoke({"result": ""}))
```

---

## 🚀 What Each File Does

| File | Lines | MCP Server | Purpose |
|------|-------|------------|---------|
| `minimal_agent.py` | ~40 | Filesystem | **Start here!** |
| `simple_agent_mcp.py` | ~50 | GitHub | API example |
| `simple_mcp_agent.py` | ~130 | Mock | Full example |

---

## ✅ Quick Test

```bash
# Install
pip install mcp langgraph

# Run
python minimal_agent.py

# Expected output:
# ✅ MCP Connected!
# Tools: 3
# Resources: X
```

---

## 🎓 Next Steps

1. ✅ Run `minimal_agent.py` 
2. ✅ Change MCP server (try GitHub!)
3. ✅ Add your own logic
4. ✅ Use MCP tools to do real work

---

## 💡 Pro Tips

- **Start with filesystem** - easiest to test
- **One node is enough** - keep it simple
- **MCP handles the tools** - you just connect!
- **Use async/await** - MCP requires it

---

## 🔗 MCP Documentation

Full docs: [MCP_DOCUMENTATION.md](./MCP_DOCUMENTATION.md)

---

**That's it! Simple as that. 🎉**

