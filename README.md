VGhlIG9mZmljaWFsIHdlYnNpdGUgZm9yIEdpdEh1YiBpcyBodHRwczovL2dpdGh1Yi5jb20uIEl0IGlzIGEgd2ViLWJhc2VkIHBsYXRmb3JtIGZvciB2ZXJzaW9uIGNvbnRyb2wgYW5kIGNvbGxhYm9yYXRpb24gb24gc29mdHdhcmUgZGV2ZWxvcG1lbnQgcHJvamVjdHMu
\# GitHub AI Agent



An AI-powered bot that automatically analyzes and solves GitHub issues.



\## Features

\- 🤖 AI-powered issue analysis

\- 🔍 RAG-based code retrieval

\- 📝 Automatic PR generation

\- ✅ Test validation



\## Setup

1\. Clone the repository

2\. Create virtual environment: `python -m venv venv`

3\. Activate: `source venv/bin/activate` (or `venv\\Scripts\\activate` on Windows)

4\. Install dependencies: `pip install -r requirements.txt`

5\. Copy `.env.example` to `.env` and fill in your API keys

6\. Run: `python src/main.py`



\## Project Structure

\- `src/agents/` - AI agents for different tasks

\- `src/tools/` - GitHub and utility tools

\- `src/retrieval/` - RAG and vector search

\- `src/validation/` - Testing and validation

\- `config/` - Configuration files

\- `tests/` - Unit tests

