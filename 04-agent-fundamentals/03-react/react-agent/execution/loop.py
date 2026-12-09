"""ReAct 内核：决策→pending→工具→观察→状态更新。"""

from dataclasses import asdict
import asyncio
import time
from typing import Callable

from execution.executor import execute
from llm import Decision, Model, ToolCall
from state import State
from tools.registry import Registry


async def run_loop(state: State, model: Model, registry: Registry, persist: Callable[[], None], *, step_limit: int | None = None) -> State:
    if step_limit is not None and (type(step_limit) is not int or step_limit < 1):
        raise ValueError("step_limit must be positive")
    if state.phase == "terminal":
        return state
    remaining = state.deadline - time.time()
    if remaining <= 0:
        state.finish("timeout")
        persist()
        return state
    if state.phase == "paused":
        state.phase = "pending" if state.pending else "deciding"
        state.reason = None
        state.event("resumed")
        persist()
    completed_steps = 0
    try:
        async with asyncio.timeout(remaining):
            while state.phase != "terminal":
                if state.pending is not None:
                    call = ToolCall(**state.pending)
                    observation = await execute(call, state, registry, persist, retries=3 if state.mode == "v3" else 1, tool_timeout=min(1.0, remaining))
                    state.messages.append(observation.message())
                    state.event("observation", call_id=call.call_id, status=observation.status, error=observation.error, attempts=observation.attempts)
                    state.pending, state.attempted, state.phase = None, 0, "deciding"
                    persist()
                    completed_steps += 1
                    if step_limit and completed_steps >= step_limit:
                        state.phase, state.reason = "paused", "step_limit"
                        state.event("paused", reason=state.reason)
                        persist()
                        return state
                    continue
                if state.rounds >= state.max_rounds:
                    state.finish("max_rounds")
                    break
                if len(state.messages) > 40:
                    state.finish("context_limit")
                    break
                # FakeModel consumes exactly 10 fixture tokens. Production needs provider accounting.
                if state.fixture_tokens + 10 > state.budget:
                    state.finish("budget_exceeded")
                    break
                state.rounds += 1
                state.fixture_tokens += 10
                state.event("model_requested", reserved_fixture_tokens=10)
                persist()
                try:
                    decision = await model.decide(state)
                except Exception as exc:
                    state.event("model_error", error_type=type(exc).__name__)
                    state.finish("model_error")
                    break
                if not isinstance(decision, Decision) or decision.fixture_tokens != 10 or not isinstance(decision.summary, str) or len(decision.summary) > 500:
                    state.finish("invalid_decision")
                    break
                state.event("decision", summary=decision.summary)
                if decision.call is None:
                    if not isinstance(decision.final, str) or not decision.final.strip() or len(decision.final) > 4000:
                        state.finish("invalid_decision")
                    else:
                        state.messages.append({"role": "assistant", "content": decision.final})
                        state.finish("completed", decision.final)
                    break
                call = decision.call
                if decision.final is not None or not isinstance(call, ToolCall) or not isinstance(call.name, str) or not isinstance(call.call_id, str) or not call.call_id or call.call_id in state.call_ids:
                    state.finish("invalid_call")
                    break
                if not isinstance(call.arguments, dict):
                    state.finish("invalid_call")
                    break
                state.call_ids.append(call.call_id)
                state.pending, state.attempted, state.phase = asdict(call), 0, "pending"
                state.messages.append({"role": "assistant", "tool_calls": [asdict(call)]})
                persist()
    except TimeoutError:
        state.finish("timeout")
    except asyncio.CancelledError:
        state.phase, state.reason = "paused", "cancelled"
        state.event("paused", reason="cancelled")
        persist()
        raise
    persist()
    return state
