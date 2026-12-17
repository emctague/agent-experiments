"""
ai.py - Simple AI chat utilities.
"""

from __future__ import annotations

import enum
from collections.abc import Callable

from ollama import ChatResponse, GenerateResponse, Message, chat, generate


class Role(enum.Enum):
    """The role (originating entity) for a chat message."""
    USER = "user"
    SYSTEM = "system"
    ASSISTANT = "assistant"
    TOOL = "tool"


Toolset = dict[str, Callable[..., str]]


class Chat:
    model: str
    context: int
    tools: Toolset
    messages: [Message]

    def __init__(self, model: str, context: int, tools: Toolset):
        self.model = model
        self.context = context
        self.tools = tools
        self.messages = []

    def say(self, message: str, role: Role = Role.USER):
        """Add a message to the AI's context."""
        self.messages.append({"role": role.value, "content": message})

    def think(
        self, message_handler: Callable[[Message]] = (lambda m: None)
    ) -> [Message]:
        response_messages = []

        while True:
            response: ChatResponse = chat(
                model=self.model,
                messages=self.messages,
                tools=self.tools.values(),
                options={"num_ctx": self.context},
            )
            self.messages.append(response.message)
            response_messages.append(response.message)
            message_handler(response.message)

            if response.message.tool_calls:
                for tc in response.message.tool_calls:
                    nm = tc.function.name
                    result = ""
                    if nm in self.tools:
                        try:
                            result = self.tools[nm](**tc.function.arguments)
                        except Exception as e:  # noqa: BLE001
                            result = repr(e)
                    else:
                        result = "Error: No such tool!"

                    # permit tools to return a few different types
                    if isinstance(result, bytes):
                        result = result.decode("ascii")
                    elif not isinstance(result, str):
                        result = str(result)

                    tool_message = {"role": "tool", "tool_name": nm, "content": result}

                    self.messages.append(tool_message)
                    message_handler(tool_message)

            else:
                break

        return response_messages


def true_or_false(model: str, system: str, message: str):
    """Issue a 'true or false' question to an AI model, without any context."""
    response: GenerateResponse = generate(
        model=model, prompt=message, system=system, format={"type": "boolean"}
    )
    return response.response == "true"


def show_message(message: Message):
    if "thinking" in message:
        print("\033[0;90m" + message["thinking"] + "\033[0m")

    if "content" in message:
        if message["role"] == "tool":
            print(f"\033[93mTOOL: {message['tool_name']}\033[94m")

        print(message["content"] + "\033[0m")
