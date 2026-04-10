"""
Configuration management for the ReAcT agent.
This module loads environment variables and provides a Config dataclass
to store configuration settings such as API keys, model names, and other parameters.
The `load_config` function reads the necessary configuration from environment variables and returns a Config instance.
"""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Config:
    llm_api_key: str
    tavily_api_key: str
    model: str = "claude-sonnet-4-6"
    max_tokens: int = 1024
    temperature: float = 0.7
    max_history: int = 10


def load_config() -> Config:
    llm_api_key = os.getenv("ANTHROPIC_API_KEY")
    tavily_api_key = os.getenv("TAVILY_API_KEY")
    model_name = os.getenv("MODEL_NAME", "claude-sonnet-4-6")
    max_tokens = int(os.getenv("MAX_TOKENS", "1024"))
    temperature = float(os.getenv("TEMPERATURE", "0.7"))
    max_history = int(os.getenv("MAX_HISTORY", "10"))

    if not llm_api_key:
        raise ValueError(
            "ANTHROPIC_API_KEY is not set in the environment variables."
        )
    if not tavily_api_key:
        raise ValueError(
            "TAVILY_API_KEY is not set in the environment variables."
        )

    return Config(
        llm_api_key=llm_api_key,
        tavily_api_key=tavily_api_key,
        model=model_name,
        max_tokens=max_tokens,
        temperature=temperature,
        max_history=max_history,
    )
