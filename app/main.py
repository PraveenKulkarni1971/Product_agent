import logging
from contextlib import asynccontextmanager

import openai
from fastapi import FastAPI, HTTPException

from app.config import get_settings
from app.graph import build_workflow
from app.schemas import DescriptionRequest, DescriptionResponse

log = logging.getLogger("uvicorn.error")


@asynccontextmanager
async def lifespan(_: FastAPI):
    s = get_settings()  # fail at startup if the API key is missing
    build_workflow()
    log.info("Ready, model=%s", s.model_name)
    yield


app = FastAPI(title="Product Description Agent", version="1.0.0", lifespan=lifespan)


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/v1/descriptions", response_model=DescriptionResponse)
async def create_description(req: DescriptionRequest):
    state = {
        "product_name": req.product_name,
        "basic_description": "", "features_benefits": "", "target_audience": "",
        "seo_keywords": "", "marketing_message": "", "final_description": "",
        "quality_score": 0, "improvements": 0,
    }
    limit = 2 * get_settings().max_improvements + 10
    try:
        return await build_workflow().ainvoke(state, {"recursion_limit": limit})
    except openai.APIError as exc:
        log.exception("LLM call failed")
        raise HTTPException(502, f"LLM provider error: {type(exc).__name__}") from exc
