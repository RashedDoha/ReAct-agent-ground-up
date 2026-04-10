from abc import ABC, abstractmethod
from typing import Dict

from anthropic import Anthropic
from anthropic.types import ContentBlock

from config import load_config


class BaseClient(ABC):
    def __init__(self):
        config = load_config()
        self.client = Anthropic(api_key=config.llm_api_key)

    @abstractmethod
    def get_response(
        self, messages: list[Dict[str, str]]
    ) -> list[ContentBlock]:
        pass
