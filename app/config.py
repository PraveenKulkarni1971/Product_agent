from functools import lru_cache
from typing import Literal

from dotenv import load_dotenv
from pydantic import SecretStr
from pydantic_settings import BaseSettings

load_dotenv()  # LangSmith reads its LANGSMITH_* variables from the environment


class Settings(BaseSettings):
    openrouter_api_key: SecretStr
    openrouter_base_url: str = "https://openrouter.ai/api/v1"
    model_name: str = "openai/gpt-4o-mini"
    temperature: float = 0.4
    max_tokens: int = 300
    quality_threshold: int = 6
    max_improvements: int = 3
    scoring_mode: Literal["random", "llm"] = "random"


@lru_cache
def get_settings() -> Settings:
    return Settings()
