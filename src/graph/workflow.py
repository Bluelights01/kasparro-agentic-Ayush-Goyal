import os
from src.utils.llm_client import LLMClient
from src.models.state import AgentState
from src.agents.data_agent import DataAgent
from src.agents.content_agent import FAQAgent, ContentAgent
from src.agents.comparison_agent import ComparisonAgent
from src.agents.publisher_agent import PublisherAgent

class Workflow:
    def __init__(self):
        # Initialize the Engine
        try:
            self.llm_client = LLMClient()
        except ValueError as e:
            print(f"❌ Config Error: {e}")
            raise e

        # Initialize the Workers
        self.data_agent = DataAgent(self.llm_client)
        self.faq_agent = FAQAgent(self.llm_client)
        self.content_agent = ContentAgent(self.llm_client)
        self.comparison_agent = ComparisonAgent(self.llm_client)
        self.publisher = PublisherAgent()

    def run(self, input_text: str):
        print("🚀 Starting Workflow...")
        
        # Initialize State
        state = AgentState(raw_text=input_text)

        # --- PHASE 1: PARSING ---
        print("\n--- PHASE 1: STRUCTURING ---")
        try:
            state.product_data = self.data_agent.parse(state.raw_text)
            print(f"✅ Internal Model Created: {state.product_data.product_name}")
        except Exception as e:
            error_msg = f"Phase 1 Failed: {e}"
            print(f"⛔ {error_msg}")
            state.errors.append(error_msg)
            return state # Stop if Phase 1 fails

        # --- PHASE 2: PARALLEL GENERATION ---
        print("\n--- PHASE 2: GENERATING CONTENT ---")
        
        # We pass the 'state.product_data' to everyone
        
        # 1. FAQ
        try:
            state.faq_page = self.faq_agent.generate(state.product_data)
            self.publisher.save(state.faq_page, "faq.json")
        except Exception as e:
            print(f"⚠️ FAQ Failed: {e}")
            state.errors.append(f"FAQ Error: {e}")

        # 2. Product Page
        try:
            state.product_page = self.content_agent.generate(state.product_data)
            self.publisher.save(state.product_page, "product_page.json")
        except Exception as e:
            print(f"⚠️ Content Failed: {e}")
            state.errors.append(f"Content Error: {e}")

        # 3. Comparison
        try:
            state.comparison_page = self.comparison_agent.compare(state.product_data)
            self.publisher.save(state.comparison_page, "comparison_page.json")
        except Exception as e:
            print(f"⚠️ Comparison Failed: {e}")
            state.errors.append(f"Comparison Error: {e}")

        print("\n✨ Workflow Complete.")
        return state