# Research Assistant AI

## Overview

Research Assistant AI is a local AI-powered research assistant built using LangChain, Ollama, and Llama 3.2.

The application takes a research topic as input, searches the web for relevant information, and generates a structured research report.

## Features

* Local LLM using Ollama and Llama 3.2
* Web search using DuckDuckGo
* Automatic report generation
* Runs completely on a local machine
* No paid API required

## Tech Stack

* Python
* LangChain
* Ollama
* Llama 3.2
* DuckDuckGo Search

## How It Works

1. User enters a research topic.
2. The system searches the web for information.
3. Search results are passed to the LLM.
4. The LLM generates a structured research report.

## Installation

```bash
python3 -m venv venv
source venv/bin/activate

pip install langchain
pip install langchain-ollama
pip install langchain-community
pip install ddgs
```

## Run

```bash
python app.py
```

## Example

Input:

Agentic AI

Output:

* Overview
* Key Concepts
* Applications
* Conclusion

## Future Improvements

* ReAct Agent
* Multi-tool support
* Memory
* PDF report generation
* LangGraph integration

## Author

Abhiram G
