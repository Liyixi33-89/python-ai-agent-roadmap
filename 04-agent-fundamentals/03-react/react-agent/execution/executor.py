"""只读工具有限重试；尝试次数与 pending 一起持久化。"""

import asyncio
from typing import Callable

from execution.observation import Observation, bounded_data
from llm import ToolCall
from state import State
from tools.registry import Registry, ToolRejected, TransientToolError


async def execute(call: ToolCall, state: State, registry: Registry, persist: Callable[[], None], retries: int, tool_timeout: float) -> Observation:
    try:
        tool = registry.validate(call)
    except ToolRejected as exc:
        return Observation(call.call_id, "error", error=exc.code)
    while state.attempted < retries:
        state.attempted += 1
        state.event("tool_started", call_id=call.call_id, tool=call.name, attempt=state.attempted)
        persist()
        try:
            async with asyncio.timeout(tool_timeout):
                result = await tool.handler(**call.arguments)
            return Observation(call.call_id, "ok", bounded_data(result), attempts=state.attempted)
        except TransientToolError:
            state.event("tool_retryable_error", call_id=call.call_id, attempt=state.attempted)
            persist()
            if state.attempted >= retries:
                return Observation(call.call_id, "error", error="retry_exhausted", attempts=state.attempted)
            await asyncio.sleep(0.01 * state.attempted)
        except TimeoutError:
            return Observation(call.call_id, "error", error="tool_timeout", attempts=state.attempted)
        except (ValueError, ArithmeticError):
            return Observation(call.call_id, "error", error="invalid_tool_result_or_input", attempts=state.attempted)
        except Exception as exc:
            state.event("tool_error", call_id=call.call_id, error_type=type(exc).__name__)
            return Observation(call.call_id, "error", error="tool_error", attempts=state.attempted)
    return Observation(call.call_id, "error", error="retry_exhausted", attempts=state.attempted)
