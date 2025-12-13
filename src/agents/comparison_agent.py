from src.utils.llm_client import LLMClient
from src.models.schemas import ProductData, ComparisonPage
from src.prompts.writer_prompts import COMPARISON_AGENT_SYSTEM_PROMPT

class ComparisonAgent:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def compare(self, product_data: ProductData) -> ComparisonPage:
        """
        Takes the internal product model, invents a competitor, 
        and generates a comparison table.
        """
        # Convert the product object to a string for the LLM to read
        data_str = product_data.model_dump_json(indent=2)
        
        # Combine instructions with the data
        full_prompt = f"{COMPARISON_AGENT_SYSTEM_PROMPT}\n\nPRODUCT A DATA:\n{data_str}"
        
        print("⚖️ Comparison Agent is analyzing competitors...")
        try:
            # We enforce the 'ComparisonPage' schema
            return self.llm_client.get_structured_data(
                prompt_text=full_prompt,
                schema=ComparisonPage
            )
        except Exception as e:
            print(f"❌ Comparison Agent Failed: {e}")
            raise e