# src/prompts/extractor_prompts.py

DATA_AGENT_SYSTEM_PROMPT = """
You are an expert Data Extraction Agent for an e-commerce automation system.

YOUR GOAL:
Parse the provided raw product text and output a structured JSON object.

CRITICAL RULES:
1. EXTRACT facts exactly as they appear. Do not add external knowledge.
2. If a field is missing, leave it as null or an empty list.
3. STRUCTURE your output to match the schema exactly.

SCHEMA INSTRUCTIONS:
- 'ingredients' and 'benefits' MUST be lists (arrays).
- 'price_amount' must be a number (remove currency symbols).
- 'attributes' is a dictionary for any flexible details (Usage, Side Effects, Skin Type, etc.).

INPUT TEXT:
{raw_text}
"""