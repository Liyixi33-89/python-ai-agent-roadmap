"""固定注册表与运行时参数校验；只读工具可有限重试。"""

from dataclasses import dataclass
from typing import Awaitable, Callable

from llm import ToolCall
from tools.calculator import calculator
from tools.search import search_notes


class TransientToolError(Exception):
    """明确声明的暂时只读故障。"""


class ToolRejected(Exception):
    def __init__(self, code: str) -> None:
        super().__init__(code)
        self.code = code


@dataclass(frozen=True)
class Tool:
    name: str
    parameter: str
    handler: Callable[..., Awaitable[dict]]
    readonly: bool = True

    def schema(self) -> dict:
        return {"type": "object", "properties": {self.parameter: {"type": "string", "minLength": 1, "maxLength": 200}}, "required": [self.parameter], "additionalProperties": False}


class Registry:
    def __init__(self, tools: list[Tool]) -> None:
        self.tools: dict[str, Tool] = {}
        for tool in tools:
            if tool.name in self.tools:
                raise ValueError("duplicate tool name")
            if not tool.readonly:
                raise ValueError("demo supports readonly tools only")
            self.tools[tool.name] = tool

    def validate(self, call: ToolCall) -> Tool:
        tool = self.tools.get(call.name)
        if tool is None:
            raise ToolRejected("unknown_tool")
        args = call.arguments
        if not isinstance(args, dict) or set(args) != {tool.parameter}:
            raise ToolRejected("invalid_arguments")
        value = args[tool.parameter]
        if not isinstance(value, str) or not value.strip() or len(value) > 200:
            raise ToolRejected("invalid_arguments")
        return tool


def build_registry(mode: str) -> Registry:
    tools = [Tool("calculator", "expression", calculator)]
    if mode != "v1":
        tools.append(Tool("search_notes", "query", search_notes))
    return Registry(tools)
