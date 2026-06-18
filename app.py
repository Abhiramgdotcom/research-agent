from langchain_ollama import ChatOllama
from langchain_community.tools import DuckDuckGoSearchRun

# Load local model
llm = ChatOllama(model="llama3.2")

# Search tool
search = DuckDuckGoSearchRun()

# User topic
topic = input("Enter research topic: ")

# Search web
search_results = search.invoke(topic)

# Ask Llama to analyze
prompt = f"""
You are a research assistant.

Research Topic:
{topic}

Search Results:
{search_results}

Create a report with:

1. Overview
2. Key Concepts
3. Applications
4. Conclusion
"""

response = llm.invoke(prompt)

print("\n===== RESEARCH REPORT =====\n")
print(response.content)