"""结构化假模型：仅本地 fixture，不调用实际 LLM。"""

import asyncio
from dataclasses import dataclass
from typing import Protocol

from state import State


@dataclass(frozen=True)
class ToolCall:
    call_id: str
    name: str
    arguments: dict


@dataclass(frozen=True)
class Decision:
    call: ToolCall | None = None
    final: str | None = None
    summary: str = ""
    fixture_tokens: int = 10


class Model(Protocol):
    async def decide(self, state: State) -> Decision: ...


class FakeModel:
    async def decide(self, state: State) -> Decision:
        await asyncio.sleep(0)
        observations = [message["observation"] for message in state.messages if message["role"] == "tool"]
        if not observations:
            if state.mode == "v1":
                return Decision(call=ToolCall("calc-1", "calculator", {"expression": "(2+3)*4"}), summary="取得可核验计算结果")
            return Decision(call=ToolCall("search-1", "search_notes", {"query": "agent"}), summary="检索本地授权资料")
        if state.mode != "v1" and len(observations) == 1:
            return Decision(call=ToolCall("calc-1", "calculator", {"expression": "(2+3)*4"}), summary="补充可核验算术结果")
        if any(observation["status"] == "error" for observation in observations):
            return Decision(final="工具出现错误；离线任务无法可靠完成。", summary="停止并报告失败证据")
        return Decision(final="fixture：计算值 20；Agent 通过工具观察更新状态。来源为本地演示资料。", summary="基于已取得观察形成演示回答")
