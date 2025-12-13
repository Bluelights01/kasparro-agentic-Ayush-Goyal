# Kasparro Applied AI Challenge: Multi-Agent Content Generation System

**Author:** [Your Name]
**Repository:** kasparro-ai-agentic-content-generation-system-[your-name]

---

## 1. Problem Statement
[cite_start]The objective of this challenge was to design and implement a **modular agentic automation system** capable of transforming a small, unstructured product dataset into structured, machine-readable content pages[cite: 4].

The specific goals were to:
1.  [cite_start]Parse raw "JSON-like" text into a clean internal model[cite: 26].
2.  [cite_start]Autonomously generate three distinct web pages: **FAQ**, **Product Description**, and **Comparison**[cite: 37].
3.  [cite_start]Ensure all outputs are strictly formatted as valid JSON[cite: 43].
4.  [cite_start]Avoid monolithic scripts in favor of a graph-based multi-agent workflow[cite: 25].

---

## 2. Solution Overview
I developed a **Multi-Agent Orchestration System** using **Python** and **LangChain** (integrated with **Google Gemini**). The system follows a **Directed Acyclic Graph (DAG)** architecture where data flows through specialized workers (Agents), each with a Single Responsibility.

### Key Features:
* **Structured State Management:** A shared `AgentState` object passes data between agents, ensuring type safety.
* [cite_start]**Hybrid Data Schema:** The system uses a "Core + Flexible" Pydantic model to handle the variability of product data while strictly enforcing essential fields[cite: 23].
* **Parallel Execution:** The content generation phase runs parallel agents for FAQs, Product Descriptions, and Comparisons to maximize efficiency.
* **Self-Healing:** The system implements retry logic and schema validation (via Pydantic) to catch and correct LLM hallucinations automatically.

---

## 3. Scopes & Assumptions

### Scopes
* The system is designed to generate exactly three artifacts: `faq.json`, `product_page.json`, and `comparison_page.json`.
* The system uses **Google Gemini 1.5 Flash** for high-speed, cost-effective JSON generation.

### Assumptions
1.  **Input Format:** The input is treated as "JSON-like" raw text (YAML/Key-Value pairs), not strict JSON. [cite_start]The parser is robust enough to handle missing quotes or irregular formatting[cite: 14].
2.  **Competitor Generation:** As per the assignment, "Product B" is fictional. [cite_start]The Comparison Agent is designed to invent realistic competitor data based on the features of the input product[cite: 42].
3.  **Strict Output:** All final outputs are forced into strict JSON structures. [cite_start]Any markdown or conversational text is stripped during the validation phase[cite: 86].

---

## 4. System Design (Mandatory)

The system is architected as a **State Machine** with five distinct agents.

### 4.1 Architecture Diagram
The following automation graph illustrates the data flow and agent interaction:

```mermaid
graph TD
    %% Nodes
    Start([🚀 Input: Raw Text]) --> DataAgent
    
    subgraph "Phase 1: Structuring (Critical)"
        DataAgent[<b>Data Agent</b><br/>Role: Parser]
        DataAgent --> DataTimeout{"Valid JSON?"}
        DataTimeout -- No --> DataRetry[Retry]
        DataRetry --> DataAgent
    end

    DataTimeout -- Yes --> Split((Split))

    subgraph "Phase 2: Generation (Parallel)"
        Split --> FAQAgent[<b>FAQ Agent</b><br/>Role: Support Bot]
        Split --> ContentAgent[<b>Content Agent</b><br/>Role: Copywriter]
        Split --> CompAgent[<b>Comparison Agent</b><br/>Role: Strategist]
    end

    subgraph "Phase 3: Formatting"
        FAQAgent --> PublisherAgent
        ContentAgent --> PublisherAgent
        CompAgent --> PublisherAgent
        PublisherAgent[<b>Publisher Agent</b><br/>Role: I/O Handler]
    end

    PublisherAgent --> Result([✅ Output: JSON Files])
```