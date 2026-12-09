"""离线模型接口示例，不发起网络请求、不依赖 SDK。"""

import asyncio
import json
from dataclasses import asdict, dataclass
from typing import Protocol


@dataclass(frozen=True)
class Usage:
    input_tokens: int
    output_tokens: int
    source: str


@dataclass(frozen=True)
class ModelResult:
    content: str
    usage: Usage | None
    request_id: str


class TransientModelError(Exception):
    """可重试的暂时故障。"""


class ModelClient(Protocol):
    async def complete(self, message: str) -> ModelResult: ...


class FakeClient:
    def __init__(self, transient_failures: int = 0, report_usage: bool = False) -> None:
        self.remaining_failures = transient_failures
        self.report_usage = report_usage
        self.calls = 0

    async def complete(self, message: str) -> ModelResult:
        self.calls += 1
        await asyncio.sleep(0)
        if self.remaining_failures:
            self.remaining_failures -= 1
            raise TransientModelError("temporary fake failure")
        # Fixture usage is deliberately not presented as provider accounting.
        usage = Usage(10, 4, "fixture") if self.report_usage else None
        return ModelResult(f"fake: {message}", usage, f"fake-{self.calls}")


async def call_model(
    client: ModelClient,
    message: str,
    *,
    timeout: float = 1.0,
    max_attempts: int = 3,
    backoff: float = 0.01,
) -> ModelResult:
    if not isinstance(message, str) or not message.strip():
        raise ValueError("message must be nonempty")
    if type(max_attempts) is not int or max_attempts < 1 or timeout <= 0 or backoff < 0:
        raise ValueError("invalid retry or timeout configuration")
    # This deadline covers all attempts and delays, not each attempt separately.
    async with asyncio.timeout(timeout):
        for attempt in range(max_attempts):
            try:
                return await client.complete(message)
            except TransientModelError:
                if attempt + 1 == max_attempts:
                    raise
                await asyncio.sleep(backoff * (2**attempt))
    raise RuntimeError("unreachable")


async def main() -> None:
    result = await call_model(FakeClient(transient_failures=1), "hello")
    print(json.dumps(asdict(result), ensure_ascii=False, indent=2))
    print("usage=null 表示未知；此示例没有真实模型、流式或付费调用。")


if __name__ == "__main__":
    asyncio.run(main())
