import logging
from fastapi import FastAPI
from app.api.routes import router

# Setup structured logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)

app = FastAPI(
    title="Aviara Automation Service",
    description="API for lead enrichment and AI intent classification"
)

app.include_router(router)