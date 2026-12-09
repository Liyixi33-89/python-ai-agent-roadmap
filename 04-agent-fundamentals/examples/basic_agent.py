"""手写只读 Agent：假模型、多工具、参数校验、终止与安全算术。

不访问网络或任意文件，不模拟真实 Token 计量；没有持久副作用幂等能力。
"""

import ast
import asyncio
import json
import math
import operator
from dataclasses import asdict, dataclass, field
from typing import Protocol


@dataclass(frozen=True)
class ToolCall:
    call_id: str
    name: str
    arguments: dict[str, object]


@dataclass(frozen=True)
class Decision:
    content: str | None = None
    calls: tuple[ToolCall, ...] = ()
    fixture_tokens: int | None = 10


@dataclass
class AgentResult:
    status: str
    answer: str | None
    rounds: int
    fixture_tokens: int
    events: list[dict[str, object]] = field(default_factory=list)


class Model(Protocol):
    async def decide(self, messages: list[dict[str, object]]) -> Decision: ...


def calculate(expression: str) -> int | float:
    if not isinstance(expression, str) or not expression.strip() or len(expression) > 200:
        raise ValueError("expression must contain 1..200 characters")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, RecursionError) as exc:
        raise ValueError("invalid expression") from exc
    if len(list(ast.walk(tree))) > 64:
        raise ValueError("expression too complex")
    binary = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
    unary = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def visit(node: ast.AST) -> int | float:
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            result = node.value
        elif isinstance(node, ast.BinOp) and type(node.op) in binary:
            result = binary[type(node.op)](visit(node.left), visit(node.right))
        elif isinstance(node, ast.UnaryOp) and type(node.op) in unary:
            result = unary[type(node.op)](visit(node.operand))
        else:
            raise ValueError("only numeric literals and + - * / are allowed")
        if not math.isfinite(result) or abs(result) > 1e12:
            raise ValueError("numeric limit exceeded")
        return result

    return visit(tree.body)


NOTES = {
    "agent": "Agent Loop：模型提出行动，执行器校验并执行工具，观察回传后继续判断。",
    "rag": "RAG：先检索授权来源，再生成答案并检查引用。",
}


async def execute_tool(call: ToolCall) -> dict[str, object]:
    await asyncio.sleep(0)
    if not isinstance(call.arguments, dict):
        return {"status": "error", "code": "invalid_arguments"}
    key = {"calculator": "expression", "search_notes": "query"}.get(call.name)
    if key is None:
        return {"status": "error", "code": "unknown_tool"}
    value = call.arguments.get(key)
    if set(call.arguments) != {key} or not isinstance(value, str) or not value.strip() or len(value) > 200:
        return {"status": "error", "code": "invalid_arguments"}
    try:
        if call.name == "calculator":
            return {"status": "ok", "value": calculate(value)}
        hits = [{"source_id": name, "text": text} for name, text in NOTES.items() if value.lower() in name]
        return {"status": "ok" if hits else "unknown", "citations": hits}
    except (ValueError, ArithmeticError):
        return {"status": "error", "code": "calculation_error"}


async def run_agent(
    model: Model,
    task: str,
    *,
    max_rounds: int = 5,
    total_timeout: float = 2.0,
    token_budget: int = 100,
) -> AgentResult:
    if not isinstance(task, str) or not task.strip() or len(task) > 4000:
        raise ValueError("task must contain 1..4000 characters")
    if type(max_rounds) is not int or max_rounds < 1 or type(token_budget) is not int or token_budget < 1 or total_timeout <= 0:
        raise ValueError("invalid execution limits")
    messages: list[dict[str, object]] = [{"role": "user", "content": task}]
    events: list[dict[str, object]] = []
    seen: set[str] = set()
    rounds = used = 0

    def finish(status: str, answer: str | None = None) -> AgentResult:
        events.append({"type": "terminated", "reason": status})
        return AgentResult(status, answer, rounds, used, events)

    try:
        async with asyncio.timeout(total_timeout):
            for rounds in range(1, max_rounds + 1):
                if used >= token_budget:
                    return finish("budget_exceeded")
                try:
                    decision = await model.decide(messages)
                except TimeoutError:
                    raise
                except Exception as exc:
                    events.append({"type": "model_error", "error_type": type(exc).__name__})
                    return finish("model_error")
                if not isinstance(decision, Decision) or not isinstance(decision.calls, tuple):
                    return finish("invalid_decision")
                if any(not isinstance(call, ToolCall) or not isinstance(call.name, str) for call in decision.calls):
                    return finish("invalid_decision")
                usage = decision.fixture_tokens
                if usage is None:
                    return finish("usage_unknown")
                if type(usage) is not int or usage < 0:
                    return finish("invalid_usage")
                used += usage
                if used > token_budget:
                    return finish("budget_exceeded")
                if decision.content is not None and decision.calls:
                    return finish("invalid_decision")
                if not decision.calls:
                    if not isinstance(decision.content, str) or not decision.content.strip() or len(decision.content) > 4000:
                        return finish("invalid_decision")
                    return finish("completed", decision.content)
                if len(decision.calls) > 4:
                    return finish("too_many_tools")
                ids = [call.call_id for call in decision.calls]
                if any(not isinstance(value, str) or not value or value in seen for value in ids) or len(set(ids)) != len(ids):
                    return finish("invalid_call_id")
                seen.update(ids)
                messages.append({"role": "assistant", "tool_calls": [asdict(call) for call in decision.calls]})
                # Sequential execution keeps this baseline deterministic.
                for call in decision.calls:
                    observation = await execute_tool(call)
                    messages.append({"role": "tool", "tool_call_id": call.call_id, "result": observation})
                    events.append({"type": "tool_result", "call_id": call.call_id, "tool": call.name, "status": observation["status"]})
    except TimeoutError:
        return finish("timeout")
    return finish("max_rounds")


class FakeModel:
    async def decide(self, messages: list[dict[str, object]]) -> Decision:
        await asyncio.sleep(0)
        observations = [message for message in messages if message["role"] == "tool"]
        if not observations:
            return Decision(calls=(ToolCall("calc-1", "calculator", {"expression": "(2 + 3) * 4"}), ToolCall("notes-1", "search_notes", {"query": "agent"})))
        results = {message["tool_call_id"]: message["result"] for message in observations}
        return Decision(content="离线假模型完成：" + json.dumps(results, ensure_ascii=False))


async def main() -> None:
    result = await run_agent(FakeModel(), "计算算式并查找 Agent 原理")
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    print("fixture_tokens 仅为测试计数，不代表实际 Token 或费用；取消会向调用方传播。")


if __name__ == "__main__":
    asyncio.run(main())
