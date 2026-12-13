from functools import lru_cache

from langchain_openai import ChatOpenAI

from app.config import get_settings


@lru_cache
def get_llm() -> ChatOpenAI:
    s = get_settings()
    return ChatOpenAI(
        model=s.model_name,
        temperature=s.temperature,
        max_tokens=s.max_tokens,
        api_key=s.openrouter_api_key,
        base_url=s.openrouter_base_url,
        timeout=60,
        max_retries=2,
    )
