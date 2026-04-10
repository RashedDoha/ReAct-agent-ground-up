from anthropic.types import MessageParam
from agent.base_agent import BaseAgent
from llm import AnthropicClient
from schemas.models import ChatMessage
from utils.read_prompt import read_summary_prompt



class ReactAgent(BaseAgent):
    def __init__(self):
        super().__init__()
        self.llm_client = AnthropicClient()
        if not hasattr(self, 'chat_history'):
            self.chat_history: list[ChatMessage] = []

    def get_llm_response(self, question: str) -> list:
        self.chat_history.append({'role': 'user', 'content': question})
        messages = self.llm_client.client.messages.create(
            model=self.cfg.model,
            system=self.get_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role=msg['role'], content=msg['content']) for msg in self.chat_history]
        )
        return messages.content
    
    def summarize_old_history(self, num_messages: int):
        """Summarizes old chat history to fit within token limits.
        num_messages: The number of most recent messages to keep in the chat history without summarization."""
        # Implement logic to summarize old chat history
        summary_prompt = read_summary_prompt(self.chat_history[:-num_messages])
        summary_response = self.llm_client.client.messages.create(
            model=self.cfg.model,
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role='user', content=summary_prompt)]
        )

        return summary_response.content


    def compact_history(self):
        """Compacts the chat history to fit within the token limits of the LLM."""
        # Implement logic to compact chat history based on token limits
        if len(self.chat_history) > self.cfg.max_history:
            self.chat_history = self.chat_history[-self.cfg.max_history:]

    def think(self):
        """Generates a response to a given question based on the agent's chat history."""
        response = self.llm_client.client.messages.create(
            model=self.cfg.model,
            system=self.get_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role=msg['role'], content=msg['content']) for msg in self.chat_history]
        )

        self.chat_history.append({"role": "assistant", "content": str(response.content)})


    def act(self):
        """Generates a response based on the agent's chat history and tools."""
        pass

    def add_to_chat_history(self, message: ChatMessage):
        """Adds a message to the agent's chat history."""
        self.chat_history.append(message)
    
    def execute(self, question: str) -> list:
        self.chat_history.append({"role": "user", "content": question})
        messages = self.llm_client.client.messages.create(
            model=self.cfg.model,
            system=self.get_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role=msg["role"], content=msg["content"]) for msg in self.chat_history]
        )
        return messages.content