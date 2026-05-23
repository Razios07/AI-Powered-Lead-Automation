import logging
from app.models.schemas import LeadInput, EnrichmentOutput

logger = logging.getLogger(__name__)

async def enrich_lead_data(lead: LeadInput) -> EnrichmentOutput:
    logger.info(f"Enriching data for company: {lead.company}")
    
    # Deterministic mock logic based on company name length
    size = "100-500" if len(lead.company) > 5 else "1-10"
    industry = "SaaS" if "tech" in lead.company.lower() else "Enterprise Services"
    domain = lead.email.split("@")[1]
    
    return EnrichmentOutput(
        linkedin_url=f"https://linkedin.com/company/{domain.split('.')[0]}",
        company_size=size,
        industry=industry
    )
    