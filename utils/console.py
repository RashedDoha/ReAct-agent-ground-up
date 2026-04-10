"""DOCSTRING
This module provides a Console class for printing messages with different styles (success, error, info) and
 a utility function `iterate` for iterating over an iterable with a progress bar.
The Console class uses the colorama library to add color to the console output, while the
`iterate` function uses the progressbar library to display a progress bar during iteration.
"""

from typing import Iterable

import progressbar
from colorama import Fore, Style, init


class Console:
    """
    Console is a utility class for printing messages to the console
    with different styles (success, error, info).
    It uses the colorama library to add color to the console output.
    """

    def __init__(self):
        init(autoreset=True)

    @staticmethod
    def print_success(message: str):
        print("✅  " + Fore.GREEN + message + Style.RESET_ALL)

    @staticmethod
    def print_error(message: str):
        print("❌  " + Fore.RED + message + Style.RESET_ALL)

    @staticmethod
    def print_info(message: str):
        print("ℹ️  " + Fore.MAGENTA + message + Style.RESET_ALL)

    @staticmethod
    def print_tool_use(tool_name: str, tool_input: str):
        print(
            f"🔧  {Fore.BLUE}Using tool: {tool_name} with input: {tool_input}{Style.RESET_ALL}"
        )

    @staticmethod
    def print_tool_result(tool_name: str, tool_result: str):
        print(
            f"🔧  {Fore.BLUE}Tool {tool_name} returned result: {tool_result}{Style.RESET_ALL}"
        )


def iterate(inputs: Iterable[float], description: str = "Processing"):
    input_list = list(inputs)
    with progressbar.ProgressBar(
        max_value=len(input_list), prefix=description
    ) as bar:
        for i, item in enumerate(input_list):
            yield item
            bar.update(i + 1)
