from pydantic import BaseModel, EmailStr, Field

class LeadInput(BaseModel):
    name: str = Field(..., min_length=2, description="Full name of the lead")
    email: EmailStr = Field(..., description="Corporate email address")
    company: str = Field(..., min_length=2, description="Company name")

class EnrichmentOutput(BaseModel):
    linkedin_url: str
    company_size: str
    industry: str

class MessageInput(BaseModel):
    message: str = Field(..., min_length=5, description="Lead's inquiry message")

class IntentOutput(BaseModel):
    intent: str
    confidence: float