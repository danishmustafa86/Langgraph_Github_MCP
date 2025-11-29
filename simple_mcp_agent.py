"""
Simple Single-Node Agent with MCP Integration
This is a minimal example showing how to create an agent with one node using MCP.
"""

from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from typing import TypedDict, List
import asyncio
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class AgentState(TypedDict):
    """State management for the agent"""
    user_input: str
    response: str
    mcp_tools: List[str]
    mcp_resources: List[str]


async def process_with_mcp(state: AgentState) -> AgentState:
    """
    Single node that processes user input.
    This is where MCP integration happens.
    """
    user_input = state["user_input"]
    
    # Initialize LLM
    llm = ChatOpenAI(
        model="gpt-4",
        temperature=0,
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )
    
    # For now, we'll simulate MCP tools and resources
    # In production, you would connect to actual MCP server here
    mcp_tools = ["read_file", "write_file", "list_directory"]
    mcp_resources = ["filesystem://project", "filesystem://docs"]
    
    # Create prompt with available MCP context
    prompt = f"""
    You are a helpful AI assistant with access to the following tools and resources:
    
    Tools: {', '.join(mcp_tools)}
    Resources: {', '.join(mcp_resources)}
    
    User Query: {user_input}
    
    Provide a helpful response.
    """
    
    # Get LLM response
    response = await llm.ainvoke(prompt)
    
    return {
        "user_input": user_input,
        "response": response.content,
        "mcp_tools": mcp_tools,
        "mcp_resources": mcp_resources
    }


def create_simple_agent() -> StateGraph:
    """
    Create a simple agent with just one node.
    """
    # Initialize the state graph
    workflow = StateGraph(AgentState)
    
    # Add the single processing node
    workflow.add_node("process", process_with_mcp)
    
    # Define the flow: START -> process -> END
    workflow.add_edge(START, "process")
    workflow.add_edge("process", END)
    
    # Compile and return the graph
    return workflow.compile()


async def run_agent(user_input: str) -> dict:
    """
    Run the agent with a user query.
    """
    # Create the agent
    agent = create_simple_agent()
    
    # Initial state
    initial_state = {
        "user_input": user_input,
        "response": "",
        "mcp_tools": [],
        "mcp_resources": []
    }
    
    # Run the agent
    result = await agent.ainvoke(initial_state)
    
    return result


async def main():
    """
    Main execution function.
    """
    print("=" * 60)
    print("Simple MCP Agent - Single Node Example")
    print("=" * 60)
    
    # Example queries
    queries = [
        "What can you help me with?",
        "How can I use the available tools?",
        "Explain your capabilities."
    ]
    
    for query in queries:
        print(f"\n🤔 User: {query}")
        result = await run_agent(query)
        print(f"🤖 Agent: {result['response']}")
        print(f"📦 Available Tools: {result['mcp_tools']}")
        print(f"📁 Available Resources: {result['mcp_resources']}")
        print("-" * 60)


if __name__ == "__main__":
    # Run the async main function
    asyncio.run(main())

