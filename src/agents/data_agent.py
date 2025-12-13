from src.utils.llm_client import LLMClient
from src.models.schemas import ProductData
from src.prompts.extractor_prompts import DATA_AGENT_SYSTEM_PROMPT

class DataAgent:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def parse(self, raw_text: str) -> ProductData:
        """
        Takes raw text, applies the Data Agent Prompt, 
        and returns a validated ProductData object.
        """
        # 1. Fill the placeholder in the prompt
        formatted_prompt = DATA_AGENT_SYSTEM_PROMPT.format(raw_text=raw_text)
        
        # 2. Call the LLM with the Strict Schema
        print("🤖 Data Agent is extracting facts...")
        try:
            product_data = self.llm_client.get_structured_data(
                prompt_text=formatted_prompt,
                schema=ProductData
            )
            print("✅ Data Extraction Complete.")
            return product_data
            
        except Exception as e:
            print(f"❌ Data Agent Failed: {e}")
            raise e