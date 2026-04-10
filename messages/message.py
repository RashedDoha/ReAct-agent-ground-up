"""
This module defines the BaseMessage and Message classes for representing
messages in a conversation.
Each message has a role (user, system, or assistant) and content.
The BaseMessage class provides properties to access the role and content
of the message, while the Message class is a concrete implementation that
can be instantiated with specific role and content values.
"""

from abc import ABC, abstractmethod
from typing import Dict, Literal

from anthropic.types import Message, MessageParam

from config import load_config
from llm import AnthropicClient
from utils.read_prompt import read_system_prompt

VALID_ROLES = ["user", "assistant"]


class BaseMessage(ABC):
    """
    BaseMessage is an abstract class that represents a message in a \
    conversation.
    Each message has a role (user, system, or assistant) and content.
    """

    def __init__(self, role: Literal["user", "assistant"], content: str):
        if not isinstance(role, str) or role not in VALID_ROLES:
            raise ValueError(f"Role must be one of {VALID_ROLES}")
        self._role = role
        self._content = content
        self.cfg = load_config()
        self.model = None

    @abstractmethod
    def make_message(self) -> Dict[str, str]:
        """
        Returns the message as a dictionary with 'role' and 'content' keys.
        This method must be implemented by any subclass of BaseMessage.
        """
        pass

    @property
    def role(self) -> Literal["user", "assistant"]:
        return "user" if self._role == "user" else "assistant"

    @property
    def content(self) -> str:
        return self._content


class LLMMessage(BaseMessage):
    """
    Message is a concrete implementation of the BaseMessage class.
    It can be instantiated with specific role and content values.
    """

    def __init__(self, role: Literal["user", "assistant"], content: str):
        super().__init__(role=role, content=content)
        self.model = AnthropicClient()

    def make_message(self, chat_history: list[MessageParam]) -> Message:
        assert (
            self.model is not None
        ), "LLM client must be initialized before making a message."
        message = self.model.client.messages.create(
            model=self.cfg.model,
            system=read_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=chat_history,
        )
        return message
