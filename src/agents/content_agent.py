from src.utils.llm_client import LLMClient
from src.models.schemas import ProductData, FAQPage, ProductDescriptionPage
from src.prompts.writer_prompts import FAQ_AGENT_SYSTEM_PROMPT, CONTENT_AGENT_SYSTEM_PROMPT

# ==========================================
# 1. THE FAQ WRITER
# ==========================================
class FAQAgent:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def generate(self, product_data: ProductData) -> FAQPage:
        """
        Generates a structured FAQ page based on the product data.
        """
        # Convert the object to a clean JSON string for the prompt
        data_str = product_data.model_dump_json(indent=2)
        
        # Add the data to the prompt instructions
        full_prompt = f"{FAQ_AGENT_SYSTEM_PROMPT}\n\nPRODUCT DATA:\n{data_str}"
        
        print("❓ FAQ Agent is brainstorming questions...")
        try:
            # We enforce the 'FAQPage' schema (List of Q&As)
            return self.llm_client.get_structured_data(
                prompt_text=full_prompt,
                schema=FAQPage
            )
        except Exception as e:
            print(f"❌ FAQ Agent Failed: {e}")
            raise e

# ==========================================
# 2. THE PRODUCT PAGE WRITER
# ==========================================
class ContentAgent:
    def __init__(self, llm_client: LLMClient):
        self.llm_client = llm_client

    def generate(self, product_data: ProductData) -> ProductDescriptionPage:
        """
        Writes the marketing product description page.
        """
        data_str = product_data.model_dump_json(indent=2)
        full_prompt = f"{CONTENT_AGENT_SYSTEM_PROMPT}\n\nPRODUCT DATA:\n{data_str}"
        
        print("✍️ Content Agent is writing copy...")
        try:
            # We enforce the 'ProductDescriptionPage' schema
            return self.llm_client.get_structured_data(
                prompt_text=full_prompt,
                schema=ProductDescriptionPage
            )
        except Exception as e:
            print(f"❌ Content Agent Failed: {e}")
            raise e