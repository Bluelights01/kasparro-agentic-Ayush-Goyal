from typing import Optional, List, Dict
from pydantic import BaseModel
from src.models.schemas import ProductData, FAQPage, ProductDescriptionPage, ComparisonPage

class AgentState(BaseModel):
    """
    The Single Source of Truth.
    This object is passed between agents, accumulating data as it goes.
    """
    # Input
    raw_text: str
    
    # Phase 1 Output
    product_data: Optional[ProductData] = None
    
    # Phase 2 Outputs
    faq_page: Optional[FAQPage] = None
    product_page: Optional[ProductDescriptionPage] = None
    comparison_page: Optional[ComparisonPage] = None
    
    # Error Tracking (Optional but good for debugging)
    errors: List[str] = []