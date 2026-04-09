from langchain_google_genai import ChatGoogleGenerativeAI
from utils.config import GEMINI_API_KEY
import os

# Set environment variable so LangChain picks it up automatically
os.environ["GOOGLE_API_KEY"] = GEMINI_API_KEY

llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")

def call_llm(prompt: str) -> str:
    response = llm.invoke(prompt)
    return response.content