
# StudyMate AI — MCP-Powered Study Assistant

## Overview

StudyMate AI is an educational AI assistant built with Python, LangGraph, Gemini, and the Model Context Protocol (MCP).

It helps students with mathematical calculations, educational research, and personalized study planning.

## Features

- AI-powered educational assistance using Google Gemini.
- MCP server integration.
- Dynamic loading of MCP tools.
- Calculator for mathematical expressions.
- Wikipedia search for educational information.
- Study planner for creating daily study schedules.
- LangGraph conditional routing for tool execution.
- Conversation memory using MemorySaver.
- Basic error handling for failed operations and invalid inputs.

## Technologies Used

- Python
- LangGraph
- LangChain
- Google Gemini
- Model Context Protocol (MCP)
- langchain-mcp-adapters
- python-dotenv

## Project Structure

```text
StudyMate-AI/
├── server.py
├── client.py
├── agent.py
├── config.py
├── main.py
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
