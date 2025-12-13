# Multi-Agent Content Generation System

A modular, agentic automation system that transforms raw product data into structured, machine-readable content pages (FAQ, Product Description, Comparison). Built with **Python**, **LangChain**, and **Google Gemini**.

---

## 🚀 Overview

This system is designed to solve the "Applied AI Engineer Challenge" by Kasparro. Instead of a monolithic script, it employs a **Multi-Agent Orchestration Workflow** where specialized AI agents collaborate to:

1.  **Parse** raw, unstructured product text into a clean internal model.
2.  **Generate** creative marketing copy and user-centric FAQs.
3.  **Strategize** by inventing a fictional competitor for comparison.
4.  **Publish** strict JSON files ready for frontend integration.

---

## 📂 Repository Structure

The project follows Domain-Driven Design principles for maximum modularity:

```text
kasparro-ai-agentic-content-generation-system/
├── data/
│   ├── input/           # Place your raw text here (product.txt)
│   └── output/          # Generated JSON files appear here
├── docs/
│   └── projectdocumentation.md  # Detailed System Design & Architecture
├── src/
│   ├── agents/          # Logic for individual workers (Data, Content, Comparison)
│   ├── graph/           # The Orchestrator (Workflow & State)
│   ├── models/          # Pydantic Schemas (The "Contracts")
│   ├── prompts/         # System Instructions for LLMs
│   ├── utils/           # Helper functions (LLM Client, Config)
│   └── main.py          # Entry point
├── .env.example         # Template for environment variables
├── requirements.txt     # Python dependencies
└── README.md