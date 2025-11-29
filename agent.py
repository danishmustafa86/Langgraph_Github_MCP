from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from typing import TypedDict



class AgentState(TypeDict):
    user_input: str
    respose:str




def agent
