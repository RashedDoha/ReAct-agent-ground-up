from __future__ import annotations
from abc import ABC, abstractmethod
from messages.message import Message
from tools import (
    calculate_sum,
    execute_code
)
from config import load_config
from utils.read_prompt import read_system_prompt



class BaseAgent(ABC):
    """
    BaseAgent is an abstract class that represents an agent in a conversation.
    Each agent has a chat history that stores messages exchanged during the\
    conversation.
    """

    def __init__(self):
        self.chat_history = []
        self.tools = [calculate_sum, execute_code]
        self.system_prompt = None
        self.llm_client = None
        self.cfg = load_config()
    
    def get_system_prompt(self):
        return read_system_prompt()
    

    def add_message(self, message: Message):
        self.chat_history.append(message)
    
    @abstractmethod
    def act(self) -> list:
        """
        Generates a response based on the agent's chat history and tools.
        This method must be implemented by any subclass of BaseAgent.
        """
        pass

    @abstractmethod
    def think(self, question: str) -> list:
        """
        Generates a response to a given question based on the agent's chat history.
        This method must be implemented by any subclass of BaseAgent.
        """
        pass
        


    @abstractmethod
    def compact_history(self):
        """
        Compacts the chat history to fit within the token limits of the LLM.
        This method must be implemented by any subclass of BaseAgent.
        """
        pass

    @abstractmethod
    def execute(self, question: str) -> str:
        """
        Executes the agent's response to a given question.
        This method must be implemented by any subclass of BaseAgent.
        """
        pass


