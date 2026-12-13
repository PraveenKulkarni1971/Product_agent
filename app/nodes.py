import logging
import random
import re

from langchain_core.messages import HumanMessage, SystemMessage

from app.config import get_settings
from app.llm import get_llm
from app.state import State

log = logging.getLogger("uvicorn.error")


async def _ask(prompt) -> str:
    return (await get_llm().ainvoke(prompt)).content


async def generate_basic_description(state: State):
    return {"basic_description": await _ask([
        SystemMessage(content="You generate short product descriptions."),
        HumanMessage(content=f"Write a brief description of '{state['product_name']}'."),
    ])}


async def add_features(state: State):
    return {"features_benefits": await _ask(
        f"List key features and benefits:\n{state['basic_description']}")}


async def identify_audience(state: State):
    return {"target_audience": await _ask(
        f"Who is the ideal target audience for this product?\n{state['basic_description']}")}


async def generate_seo_keywords(state: State):
    return {"seo_keywords": await _ask(
        f"Generate SEO keywords for this product:\n{state['basic_description']}")}


async def create_marketing_message(state: State):
    combined = (
        f"Features:\n{state['features_benefits']}\n\n"
        f"Audience:\n{state['target_audience']}\n\n"
        f"SEO:\n{state['seo_keywords']}"
    )
    return {"marketing_message": await _ask(
        f"Create a compelling marketing message using:\n{combined}")}


async def polish_final_description(state: State):
    return {"final_description": await _ask(
        f"Polish and finalize:\n{state['marketing_message']}")}


async def evaluate_quality(state: State):
    """'random' mirrors the notebook's simulated score; 'llm' asks the model."""
    if get_settings().scoring_mode == "llm":
        reply = await _ask(
            "Rate this product description's persuasiveness from 1 to 10. "
            f"Reply with the number only.\n{state['final_description']}")
        match = re.search(r"\d+", reply)
        score = min(int(match.group()), 10) if match else 0
    else:
        score = random.randint(3, 7)
    log.info("Quality score: %s", score)
    return {"quality_score": score}


async def improve_description(state: State):
    return {
        "final_description": await _ask(
            "Improve this product description to make it more persuasive:\n"
            f"{state['final_description']}"),
        "improvements": state["improvements"] + 1,
    }
