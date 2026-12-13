from pydantic import BaseModel, Field


class DescriptionRequest(BaseModel):
    product_name: str = Field(min_length=2, max_length=200,
                              examples=["Smart Water Bottle"])


class DescriptionResponse(BaseModel):
    product_name: str
    basic_description: str
    features_benefits: str
    target_audience: str
    seo_keywords: str
    marketing_message: str
    final_description: str
    quality_score: int
    improvements: int
