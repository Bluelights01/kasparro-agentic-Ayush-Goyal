from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field

# ==========================================
# 1. THE INTERNAL DATA MODEL (The Input)
# Used by: Data Agent -> All other Agents
# ==========================================

class ProductData(BaseModel):
    """
    The 'Clean Internal Model' required by Assignment Point #1.
    Uses a Hybrid approach: Strict Core + Flexible Attributes.
    """
    # --- CORE FIELDS (Strictly Required) ---
    product_name: str = Field(description="Official name of the product")
    price_amount: float = Field(description="Numeric price value only")
    price_currency: str = Field(description="ISO currency code, e.g., INR, USD")
    
    # We enforce lists for these to enable the Comparison Agent logic later
    ingredients: List[str] = Field(default_factory=list, description="List of key active ingredients")
    benefits: List[str] = Field(default_factory=list, description="List of primary product claims")

    # --- FLEXIBLE BUCKET (Handles Variation) ---
    # Stores 'How to Use', 'Skin Type', 'Side Effects', etc. without breaking the schema.
    attributes: Dict[str, Any] = Field(
        default_factory=dict, 
        description="Dictionary of other details like usage, warnings, skin_type, etc."
    )

# ==========================================
# 2. THE OUTPUT MODELS (The Final Pages)
# Used by: Publisher Agent -> JSON Files
# ==========================================

# --- FAQ Page Structure ---
class FAQItem(BaseModel):
    question: str
    answer: str
    category: str = Field(description="e.g., Usage, Safety, Informational")

class FAQPage(BaseModel):
    """Output schema for faq.json"""
    title: str = "Frequently Asked Questions"
    items: List[FAQItem] = Field(description="List of at least 15 Q&A pairs")

# --- Product Description Page Structure ---
class ProductDescriptionPage(BaseModel):
    """Output schema for product_page.json"""
    headline: str = Field(description="Catchy marketing headline")
    main_description: str = Field(description="Compelling product copy")
    key_features: List[str] = Field(description="Bulleted highlights")
    target_audience: str = Field(description="Who this product is for")

# --- Comparison Page Structure ---
class ComparisonRow(BaseModel):
    feature: str = Field(description="The aspect being compared (e.g., Price, Ingredient)")
    product_a_value: str = Field(description="Value for GlowBoost")
    product_b_value: str = Field(description="Value for the fictional Competitor")

class ComparisonPage(BaseModel):
    """Output schema for comparison_page.json"""
    title: str = "Product Comparison"
    competitor_name: str = Field(description="Name of the fictional Product B")
    comparison_table: List[ComparisonRow]
    summary: str = Field(description="Brief text summarizing why Product A is better")