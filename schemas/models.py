from pydantic import BaseModel, Field
from typing import Dict, Any, Literal, TypedDict


class ChatMessage(TypedDict):
    role: Literal["user", "assistant"]
    content: str

class Tool(BaseModel):
    name: str = Field(..., description="The name of the tool")
    description: str = Field(..., description="A brief description of the tool")
    parameters: Dict[str, Any] = Field(..., description="The parameters required by the tool")


class Thought(BaseModel):
    text: str = Field(..., description="The text of the thought")
    reasoning: str = Field(..., description="The reasoning behind the thought")
    plan: str = Field(..., description="The plan associated with the thought")
    criticism: str = Field(..., description="The criticism of the thought")
    speak: str = Field(..., description="The spoken representation of the thought")

class Action(BaseModel):
    tool: Tool = Field(..., description="The tool to be used for the action")
    tool_input: Dict[str, Any] = Field(..., description="The input parameters for the tool")
