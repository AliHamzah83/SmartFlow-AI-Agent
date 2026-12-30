# SmartFlow AI Agent

An AI-powered request classification and email routing assistant.
## Demo Screenshot
![SmartFlow AI Demo](Screenshot%202026-12-27%20204019.png)
## Overview
SmartFlow AI allows employees to submit workplace requests
through a conversational interface.

The agent classifies requests, identifies the appropriate
department and priority, generates email drafts using an LLM,
and sends approved messages through Gmail.

## Features
- Natural language request processing
- AI-powered request classification
- Department identification (IT, HR, Finance, General)
- Priority detection
- LLM-based email generation
- Tool Calling for email draft preparation
- Human approval before sending
- Editable email drafts
- Gmail SMTP integration
- Streamlit chat interface

## Technology Stack
- Python
- Ollama (Qwen2.5)
- Streamlit
- SMTP
- Git

## Workflow
User Request → LLM Classification → Tool Calling →
Email Draft → Human Approval → Gmail Delivery

## Project Status
MVP implemented and locally tested.

## Security
- Environment variables are stored in `.env`.
- Sensitive credentials are excluded from Git.
- Email sending requires user approval.
