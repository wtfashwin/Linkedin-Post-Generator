from dotenv import load_dotenv
from langchain_groq import ChatGroq
import os

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY environment variable not found.")

# Groq retires model ids from time to time (llama-3.1-70b-versatile in January 2025,
# llama-3.3-70b-versatile in August 2026), so the id can be set without editing code.
DEFAULT_GROQ_MODEL = "openai/gpt-oss-120b"
model_name = os.getenv("GROQ_MODEL", DEFAULT_GROQ_MODEL)

llm = ChatGroq(groq_api_key=groq_api_key, model_name=model_name)

if __name__ == "__main__":
    res = llm.invoke("what's the us currency")
    print(res)