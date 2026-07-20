# AI Chatbot, Agent API, and End-to-End AI Application

A modular AI application built using Google Gemini, LangChain, FastAPI, and Streamlit.

This project was developed progressively through three layers:

1. **L1-01 — LangChain-Based Chatbot**
2. **L2-03 — AI Agent API Service**
3. **L3-02 — End-to-End AI Application**

Each layer builds on the previous one.

---

# 1. Project Overview

The project demonstrates the development of an AI application from a basic conversational chatbot to a complete web-based application.

The architecture follows this progression:

```text
L1-01: Core AI Chatbot
        ↓
L2-03: REST API Service
        ↓
L3-02: Web Application

┌─────────────────────────┐
│    Streamlit Frontend   │
│        L3-02             │
└────────────┬────────────┘
             │
             │ HTTP Request
             ▼
┌─────────────────────────┐
│      FastAPI API        │
│        L2-03            │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│    Chatbot / Agent      │
│       Logic             │
│        L1-01            │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│       LangChain         │
│   Prompt & LLM Flow     │
└────────────┬────────────┘
             │
             ▼
┌─────────────────────────┐
│      Google Gemini      │
│          LLM            │
└─────────────────────────┘
             │
             ▼
┌─────────────────────────┐
│        Response         │
│                         │
└─────────────────────────┘


# 1. Project structure

langchain-chatbot/
│
├── app/
│   ├── __init__.py
│   ├── api.py
│   ├── chatbot.py
│   ├── llm.py
│   ├── main.py
│   └── prompts.py
│
├── frontend/
│   └── app.py
│
├── tests/
│   └── test_api.py
│
├── .env
├── .gitignore
├── README.md
└── requirements.txt