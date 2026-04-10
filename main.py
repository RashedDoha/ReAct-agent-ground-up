from agent.react_agent import ReactAgent
from llm.client import AnthropicClient
from messages import LLMMessage
from utils.console import Console
from tools import calculate_sum
from logger import Logger
from utils.read_prompt import read_system_prompt



def main():
    Console.print_info("Welcome to the ReAcT Agent!")
    Console.print_success("Initialization successful.")
    logger = Logger()
    logger.log_info("Agent started successfully.")
    # logger.log_error("This is an error message for testing purposes.")
    # logger.log_critical("This is a critical message for testing purposes.")
    
    agent = ReactAgent()
    Console.print_info("Agent initialized successfully.")
    question = "Search the web for the latest news on the Iran war in 2026"
    Console.print_info(f"Question: {question}")
    response = agent.execute(question)
    for block in response:
        print(block.text)
        print("\n---\n")


if __name__ == "__main__":
    main()
