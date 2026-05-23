from fastapi import APIRouter, HTTPException, Depends
from app.core.security import get_api_key
from app.models.schemas import LeadInput, EnrichmentOutput, MessageInput, IntentOutput
from app.services.enrichment import enrich_lead_data
from app.services.ai import classify_intent

router = APIRouter()

@router.post("/enrich", response_model=EnrichmentOutput)
async def enrich_endpoint(lead: LeadInput, api_key: str = Depends(get_api_key)):
    try:
        return await enrich_lead_data(lead)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Enrichment service failed")

@router.post("/classify", response_model=IntentOutput)
async def classify_endpoint(payload: MessageInput, api_key: str = Depends(get_api_key)):
    try:
        return await classify_intent(payload.message)
    except Exception as e:
        raise HTTPException(status_code=500, detail="Classification service failed")