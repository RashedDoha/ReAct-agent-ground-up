from typing import Any, Literal, TypedDict

from pydantic import BaseModel, ConfigDict, Field


class ChatMessage(TypedDict):
    role: Literal["user", "assistant"]
    content: str


class ToolCall(BaseModel):
    name: str = Field(..., description="The name of the tool to use")
    arguments: dict[str, Any] = Field(
        ..., description="The arguments to pass to the tool"
    )


class Thought(BaseModel):
    model_config = ConfigDict(extra="forbid")
    text: str = Field(..., description="The text of the thought")
    reasoning: str = Field(..., description="The reasoning behind the thought")
    plan: str = Field(..., description="The plan associated with the thought")
    criticism: str = Field(..., description="The criticism of the thought")
    speak: str = Field(
        ..., description="The spoken representation of the thought"
    )
    tool: ToolCall = Field(..., description="The tool to invoke")


class Action(BaseModel):
    model_config = ConfigDict(extra="forbid")
    tool: ToolCall = Field(..., description="The tool to invoke")
