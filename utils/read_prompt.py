from prompt.tool_prompt import get_tools
from schemas.models import ChatMessage


def read_system_prompt():
    with open("prompt/system_prompt.txt", "r", encoding="utf-8") as f:
        text = f.read()
        text = text.format(tools=get_tools())
    return text


def read_summary_prompt(chats: list[ChatMessage]):
    with open("prompt/summary_prompt.txt", "r", encoding="utf-8") as f:
        text = f.read()
        text = text.format(chats=chats)
    return text


def read_final_answer_prompt(results: list[dict[str, str]]):
    with open("prompt/final_prompt.txt", "r", encoding="utf-8") as f:
        text = f.read()
        text = text.format(results=results)
    return text
