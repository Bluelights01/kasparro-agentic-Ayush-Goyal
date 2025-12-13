# src/utils/llm_client.py
import os
from typing import Type, TypeVar
from pydantic import BaseModel
from langchain_google_genai import ChatGoogleGenerativeAI # <--- CHANGED
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Generic Type for Pydantic Models
T = TypeVar("T", bound=BaseModel)

class LLMClient:
    def __init__(self):
        # 1. Check for Google API Key
        api_key = os.getenv("GOOGLE_API_KEY")
        if not api_key:
            raise ValueError("GOOGLE_API_KEY not found. Please check your .env file.")
            
        # 2. Initialize Gemini
        # We use temperature=0 for strict, deterministic output
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",  # or "gemini-1.5-pro"
            temperature=0,
            google_api_key=api_key
        )

    def get_structured_data(self, prompt_text: str, schema: Type[T]) -> T:
        """
        Generic function to get validated JSON from Gemini.
        """
        # 1. Bind the schema to the model
        # Gemini supports 'with_structured_output' natively in LangChain
        structured_llm = self.llm.with_structured_output(schema)
        
        # 2. Invoke
        try:
            result = structured_llm.invoke(prompt_text)
            return result
        except Exception as e:
            print(f"Gemini Client Error: {e}")
            raise e