# MCP (Model Context Protocol) Documentation

## What is MCP?

**MCP (Model Context Protocol)** is an open protocol developed by Anthropic that enables secure, controlled connections between AI applications and external data sources and tools. It provides a standardized way for AI assistants to:

- Access local and remote resources
- Execute tools and functions
- Interact with external services
- Maintain context across interactions

## Why Use MCP?

- **Standardized Integration**: Connect to any MCP-compatible server without custom code
- **Security**: Built-in permission controls and secure communication
- **Extensibility**: Easily add new tools and data sources
- **Context Management**: Efficient handling of large contexts
- **Interoperability**: Works across different AI frameworks and applications

## Best Libraries for Using MCP

### Python

For Python development, the **official MCP Python SDK** is the best choice:

```bash
pip install mcp
```

**Key Features:**
- Official support from Anthropic
- Full protocol implementation
- Server and client capabilities
- Async/await support
- Type hints and good documentation

### Alternative/Complementary Libraries

1. **`anthropic`** - For Claude API integration
   ```bash
   pip install anthropic
   ```

2. **`langchain-mcp`** or **LangGraph integration**
   - Integrate MCP with LangChain/LangGraph workflows
   ```bash
   pip install langchain-mcp
   ```

## Architecture Overview

```
┌─────────────────┐
│   AI Agent      │
│  (Your Code)    │
└────────┬────────┘
         │
         ├─── MCP Client
         │
         ├─── MCP Protocol
         │
         ├─── MCP Server(s)
         │    ├─── File System
         │    ├─── Database
         │    ├─── APIs
         │    └─── Custom Tools
         │
└────────┴────────┘
```

## Installation

### Required Packages

```bash
# Core MCP package
pip install mcp

# For LangGraph integration
pip install langgraph langchain-openai langchain-core

# For environment management
pip install python-dotenv

# Optional: For specific MCP servers
pip install anthropic
```

## Creating a Simple Agent with One Node Using MCP

### Basic Structure

```python
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict
import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# Define Agent State
class AgentState(TypedDict):
    user_input: str
    response: str
    mcp_tools: list
    mcp_resources: list

# MCP Client Setup
async def setup_mcp_client():
    """Initialize MCP client connection"""
    server_params = StdioServerParameters(
        command="path/to/mcp-server",  # Your MCP server command
        args=[]
    )
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # List available tools
            tools = await session.list_tools()
            
            # List available resources
            resources = await session.list_resources()
            
            return session, tools, resources

# Single Node Agent Function
async def agent_node(state: AgentState) -> AgentState:
    """
    Single node that processes user input using MCP tools
    """
    user_input = state["user_input"]
    
    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4", temperature=0)
    
    # Setup MCP connection
    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@modelcontextprotocol/server-filesystem", "/path/to/directory"]
    )
    
    response_text = ""
    mcp_tools_list = []
    mcp_resources_list = []
    
    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()
            
            # Get available tools and resources
            tools_response = await session.list_tools()
            mcp_tools_list = [tool.name for tool in tools_response.tools]
            
            resources_response = await session.list_resources()
            mcp_resources_list = [res.uri for res in resources_response.resources]
            
            # Process user input with LLM
            prompt = f"""
            User Input: {user_input}
            
            Available MCP Tools: {mcp_tools_list}
            Available Resources: {mcp_resources_list}
            
            Provide a helpful response.
            """
            
            response = await llm.ainvoke(prompt)
            response_text = response.content
    
    return {
        "user_input": user_input,
        "response": response_text,
        "mcp_tools": mcp_tools_list,
        "mcp_resources": mcp_resources_list
    }

# Build the Graph
def create_agent():
    """Create a single-node agent with MCP"""
    workflow = StateGraph(AgentState)
    
    # Add single node
    workflow.add_node("agent", agent_node)
    
    # Define edges
    workflow.add_edge(START, "agent")
    workflow.add_edge("agent", END)
    
    # Compile the graph
    return workflow.compile()

# Run the agent
async def run_agent(user_input: str):
    """Execute the agent with user input"""
    agent = create_agent()
    
    initial_state = {
        "user_input": user_input,
        "response": "",
        "mcp_tools": [],
        "mcp_resources": []
    }
    
    result = await agent.ainvoke(initial_state)
    return result

# Main execution
if __name__ == "__main__":
    user_query = "What can you help me with?"
    result = asyncio.run(run_agent(user_query))
    print(f"Response: {result['response']}")
    print(f"Available Tools: {result['mcp_tools']}")
    print(f"Available Resources: {result['mcp_resources']}")
```

## Common MCP Servers

### 1. File System Server
```bash
npx -y @modelcontextprotocol/server-filesystem /path/to/directory
```

### 2. GitHub Server
```bash
npx -y @modelcontextprotocol/server-github
```

### 3. PostgreSQL Server
```bash
npx -y @modelcontextprotocol/server-postgres
```

### 4. Google Drive Server
```bash
npx -y @modelcontextprotocol/server-gdrive
```

## Configuration Example

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
MCP_SERVER_PATH=/path/to/your/mcp/server
MCP_ALLOWED_DIRECTORY=/path/to/allowed/directory
```

## Key Concepts

### 1. **Tools**
Functions that the agent can call to perform actions:
- Read/write files
- Query databases
- Call APIs
- Execute commands

### 2. **Resources**
Data sources that provide context:
- File contents
- Database records
- Web content
- Documentation

### 3. **Prompts**
Pre-configured prompt templates that can be reused

### 4. **Sampling**
Ability for servers to request LLM completions

## Best Practices

1. **Error Handling**: Always wrap MCP calls in try-except blocks
2. **Async Operations**: Use async/await for all MCP operations
3. **Resource Cleanup**: Use context managers (`async with`) for proper cleanup
4. **Security**: Validate all inputs and limit file system access
5. **Logging**: Log MCP operations for debugging
6. **Timeouts**: Set appropriate timeouts for MCP operations

## Troubleshooting

### Common Issues

1. **Connection Errors**
   - Check if MCP server is running
   - Verify server command and arguments
   - Check network permissions

2. **Tool Not Found**
   - Verify tools are properly registered
   - Check tool names match exactly
   - Ensure server initialization completed

3. **Async Issues**
   - Use `asyncio.run()` for main execution
   - Ensure all MCP operations are awaited
   - Check event loop is running

## Example Use Cases

1. **File Management Agent**: Read/write files using filesystem MCP server
2. **Code Analysis Agent**: Analyze codebases with appropriate tools
3. **Data Query Agent**: Query databases using PostgreSQL MCP server
4. **Research Agent**: Access multiple data sources simultaneously

## Next Steps

1. Install the MCP package: `pip install mcp`
2. Choose an MCP server (or create your own)
3. Implement the single-node agent
4. Test with simple queries
5. Expand with more sophisticated logic

## Resources

- [MCP Official Documentation](https://modelcontextprotocol.io)
- [MCP GitHub Repository](https://github.com/modelcontextprotocol)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [LangGraph Documentation](https://langchain-ai.github.io/langgraph/)

## Summary

**Best Library**: `mcp` (official Python SDK)

**Installation**:
```bash
pip install mcp langgraph langchain-openai python-dotenv
```

**Key Advantage**: Direct integration with Claude and other AI systems, standardized protocol for tool and resource access, excellent for building context-aware agents.

