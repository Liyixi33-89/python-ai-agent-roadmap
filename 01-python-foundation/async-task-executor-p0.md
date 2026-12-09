---
title: P0 实战：有界异步任务执行器
stage: python-foundation
kind: exercise
level: intermediate
estimated_time: 3h
prerequisites:
  - 01-python-foundation/07-asyncio.md
  - 01-python-foundation/09-exception-handling.md
tags: [Python, asyncio, concurrency, P0]
status: not_started
---

# P0 实战：有界异步任务执行器

## 目标与边界

实现一个标准库异步执行器，掌握并发上限、单任务超时、批次截止时间、结构化取消、结果顺序和失败隔离。它是教学基线，不是生产队列：不提供跨进程持久化、分布式限流、重试调度或 exactly-once。

## 输入输出契约

输入是唯一 `task_id`、模拟耗时 `delay` 和单任务 `timeout`；执行器接受 `concurrency` 与可选 `total_timeout`。输出按输入顺序排列的结果，包含 `task_id`、`status`、`error`。并发峰值不得超过配置值。

## 参考实现

```python
from __future__ import annotations

import asyncio
from dataclasses import dataclass
from typing import Iterable


@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    delay: float
    timeout: float


@dataclass(frozen=True)
class TaskResult:
    task_id: str
    status: str
    error: str | None = None


async def run_tasks(
    specs: Iterable[TaskSpec],
    *,
    concurrency: int = 4,
    total_timeout: float | None = None,
) -> tuple[list[TaskResult], int]:
    items = list(specs)
    if isinstance(concurrency, bool) or not isinstance(concurrency, int) or concurrency < 1:
        raise ValueError("concurrency must be a positive integer")
    if total_timeout is not None and total_timeout <= 0:
        raise ValueError("total_timeout must be positive")
    ids = [item.task_id for item in items]
    if any(not isinstance(item.task_id, str) or not item.task_id.strip() for item in items):
        raise ValueError("task_id must be non-empty")
    if len(ids) != len(set(ids)):
        raise ValueError("task_id must be unique")
    for item in items:
        if item.delay < 0 or item.timeout <= 0:
            raise ValueError("delay must be non-negative and timeout positive")

    semaphore = asyncio.Semaphore(concurrency)
    active = peak = 0
    results: list[TaskResult | None] = [None] * len(items)

    async def execute(index: int, spec: TaskSpec) -> None:
        nonlocal active, peak
        async with semaphore:
            active += 1
            peak = max(peak, active)
            try:
                try:
                    async with asyncio.timeout(spec.timeout):
                        await asyncio.sleep(spec.delay)
                    results[index] = TaskResult(spec.task_id, "success")
                except TimeoutError:
                    results[index] = TaskResult(spec.task_id, "timeout", "timeout")
            finally:
                active -= 1

    async def batch() -> None:
        async with asyncio.TaskGroup() as group:
            for index, spec in enumerate(items):
                group.create_task(execute(index, spec), name=f"learning-task:{spec.task_id}")

    if total_timeout is None:
        await batch()
    else:
        async with asyncio.timeout(total_timeout):
            await batch()

    return [item for item in results if item is not None], peak


async def main() -> None:
    specs = [TaskSpec(str(i), 0.02 * (i + 1), 0.05) for i in range(6)]
    results, peak = await run_tasks(specs, concurrency=2, total_timeout=1)
    print(results)
    print("peak concurrency:", peak)


if __name__ == "__main__":
    asyncio.run(main())
```

## 必测失败与边界

- `concurrency=0`、`True`、`1.5`：拒绝；注意 `bool` 是 `int` 子类。
- 空白或重复 task_id：拒绝。
- `delay < 0`、`timeout <= 0`：拒绝。
- 单任务超时：该任务结果为 timeout，其余任务继续。
- 批次总超时：向上传播 `TimeoutError`，TaskGroup 收尾并取消子任务。
- 父协程取消：`CancelledError` 必须传播，子任务应被收尾；禁止吞掉取消异常。
- 任务抛出非超时异常：明确选择“失败即取消同组”或“单任务隔离”；本参考实现的未捕获异常会触发 TaskGroup 取消语义。

## 验收

```bash
python -m unittest discover -s tests -v
python 01-python-foundation/examples/async_tasks.py
```

补充至少 8 个测试，覆盖上述场景。记录 Python 版本、命令、通过数和未覆盖项。真实网络 I/O 应使用可取消的异步客户端；CPU 密集工作应评估进程池，而不是盲目增加协程数。

## 复盘

解释 Semaphore 与 TaskGroup 各自负责什么；解释单任务超时和批次 deadline 的差别；说明取消为什么不是普通业务错误。
