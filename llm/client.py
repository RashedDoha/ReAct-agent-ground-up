from anthropic.types import ContentBlock

from config import load_config

from .base_client import BaseClient


class AnthropicClient(BaseClient):
    """
    AnthropicClient is a concrete implementation of the BaseClient class.
    It uses the Anthropic API to generate responses based on a list of\
    messages."""

    def __init__(self):
        super().__init__()
        self.config = load_config()

    def __new__(cls):
        if not hasattr(cls, "_instance"):
            cls._instance = super(AnthropicClient, cls).__new__(cls)
        return cls._instance

    def get_response(self, messages: list) -> list[ContentBlock]:
        message = self.client.messages.create(
            max_tokens=self.config.max_tokens,
            messages=messages,
            model=self.config.model,
        )

        return message.content
