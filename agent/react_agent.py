import json
from typing import Optional

from anthropic.types import MessageParam

from agent.base_agent import BaseAgent
from llm import AnthropicClient
from logger import Logger
from schemas.models import ChatMessage, Thought
from tools.base_tool import calculate_sum, execute_code, search_web
from utils.console import Console
from utils.read_prompt import read_final_answer_prompt, read_summary_prompt


class ReactAgent(BaseAgent):

    def __init__(self):
        super().__init__()
        self.llm_client = AnthropicClient()
        if not hasattr(self, "chat_history"):
            self.chat_history: list[ChatMessage] = []
        Console.print_success("✅ " + "ReactAgent initialized successfully.")
        self.logger = Logger()
        self.thought: Thought | None = None
        self.max_attempts: int = 3
        self.attempts: int = 0
        self.last_message: list[dict[str, str]] | None = None
        self.results: list[dict[str, str]] = []

    def summarize_old_history(self, num_messages: int):
        """Summarizes old chat history to fit within token limits.
        num_messages: The number of most recent messages to keep in the chat history without summarization.
        """
        # Implement logic to summarize old chat history
        summary_prompt = read_summary_prompt(self.chat_history[:-num_messages])
        summary_response = self.llm_client.client.messages.create(
            model=self.cfg.model,
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role="user", content=summary_prompt)],
        )

        return summary_response.content

    def compact_history(self):
        """Compacts the chat history to fit within the token limits of the LLM."""
        # Implement logic to compact chat history based on token limits
        if len(self.chat_history) > self.cfg.max_history:
            self.chat_history = self.chat_history[-self.cfg.max_history:]

    def execute_tool(self, tool_name: str, tool_params: str) -> str:
        """Executes a tool based on the tool name and parameters."""
        # Implement logic to execute the tool based on its name and parameters
        # This is a placeholder implementation and should be replaced with actual execution logic
        if tool_name == "calculate_sum":
            params = json.loads(tool_params)
            result = calculate_sum(params["a"], params["b"])
            Console.print_info(
                f"🧮 Calculated sum - {params['a']} + {params['b']} = {result}"
            )
            return f"The sum of {params['a']} and {params['b']} is {result}."
        elif tool_name == "execute_code":
            result = execute_code(tool_params)
            Console.print_info(f"💻 Executed code - Result: {result}")
            return f"Code execution result: {result}"
        elif tool_name == "search_web":
            result = search_web(tool_params)
            Console.print_info(f"🌐 Web search results: {result}")
            return f"Web search results: {result}"
        else:
            Console.print_info(f"❌ Unknown tool: {tool_name}")
            return f"Unknown tool: {tool_name}"

    def think(self, question: str) -> Optional[dict[str, str]]:
        """Generates a response to a given question based on the agent's chat history."""
        Console.print_info("🧠 Thinking...")
        response = self.llm_client.client.messages.create(
            model=self.cfg.model,
            system=self.get_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=[MessageParam(role="user", content=question)],
            tools=[
                {
                    "name": "thought",
                    "description": "Structure your reasoning before acting",
                    "input_schema": Thought.model_json_schema(),
                }
            ],
            tool_choice={
                "type": "tool",
                "name": "thought",
            },  # forces Claude to use this tool
        )
        Console.print_info(f"💡 Raw thought response: {response.content}")
        tool_block = next(b for b in response.content if b.type == "tool_use")
        self.thought = Thought.model_validate(tool_block.input)

        messages = [{"role": "user", "content": question}]
        messages += [{"role": "assistant", "content": response.content}]
        if self.last_message:
            self.last_message += messages
        else:
            self.last_message = messages

        Console.print_info(f"💡 Thought: {self.thought.text}")
        Console.print_info(
            f"🔧 Tool: {self.thought.tool.name} | Args: {self.thought.tool.arguments}"
        )
        return self.act()

    def act(self) -> dict[str, str] | None:
        """Generates a response based on the agent's chat history and tools."""
        Console.print_info("🤖 Acting...")
        last_user_message = (
            self.last_message[-2]["content"]
            if self.last_message and len(self.last_message) >= 2
            else ""
        )
        last_user_message = (
            f"Let's try again. {last_user_message}"
            if last_user_message
            else "Let's try again."
        )
        if self.thought is None:
            Console.print_error("No valid thought available to act on.")
            if self.attempts < self.max_attempts:
                Console.print_info(
                    f"Trying again... (Attempt {self.attempts + 1}/{self.max_attempts})"
                )
                Console.print_info("Calling think() to generate a thought...")
                self.think(last_user_message)
                self.attempts += 1
            else:
                Console.print_error(
                    "Maximum attempts reached. Unable to generate a valid thought."
                )
                self.logger.log_error(
                    "Maximum attempts reached. Unable to generate a valid thought."
                )
                return
        else:
            self.logger.log_info(
                "Valid thought generated. Proceeding to execute the tool."
            )
            tool_name = self.thought.tool.name
            tool_args = self.thought.tool.arguments
            Console.print_info(
                f"Executing tool: {tool_name} with arguments: {tool_args}"
            )
            tool_response = self.execute_tool(tool_name, json.dumps(tool_args))
            Console.print_info(f"Tool response: {tool_response}")
            self.logger.log_info(
                f"Executed tool: {tool_name} with response: {tool_response}"
            )

        self.results.append({"result": tool_response})

    def execute(self, question: str):
        self.chat_history.append({"role": "user", "content": question})
        self.think(question)
        final_response = ""
        with self.llm_client.client.messages.stream(
            model=self.cfg.model,
            system=self.get_system_prompt(),
            max_tokens=self.cfg.max_tokens,
            messages=[
                MessageParam(
                    role="user", content=read_final_answer_prompt(self.results)
                )
            ],
        ) as stream:
            for message in stream.text_stream:
                final_response += message
                print(message, end="", flush=True)

        print("#" * 50)
        if "Final Answer:" in final_response:
            final_answer = final_response.split("Final Answer:")[1].strip()
            Console.print_success(f"Final Answer: {final_answer}")
        else:
            Console.print_error("Final answer not found in the response.")
            self.logger.log_error("Final answer not found in the response.")
