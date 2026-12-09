"""标准库异步基线：受限并发、单项超时与结构化取消。"""

import asyncio
import json
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class TaskSpec:
    task_id: str
    delay: float
    timeout: float


@dataclass(frozen=True)
class TaskResult:
    task_id: str
    status: str
    value: str | None = None
    error: str | None = None


async def run_tasks(
    tasks: list[TaskSpec], concurrency: int = 2, total_timeout: float = 2.0
) -> tuple[list[TaskResult], int]:
    if type(concurrency) is not int or concurrency <= 0:
        raise ValueError("concurrency must be a positive integer")
    if total_timeout <= 0:
        raise ValueError("total_timeout must be positive")
    ids = [task.task_id for task in tasks]
    if len(set(ids)) != len(ids) or any(not task_id for task_id in ids):
        raise ValueError("task IDs must be nonempty and unique")
    if any(task.delay < 0 or task.timeout <= 0 for task in tasks):
        raise ValueError("delay must be nonnegative and timeout positive")

    semaphore = asyncio.Semaphore(concurrency)
    active = peak = 0
    results: dict[str, TaskResult] = {}

    async def execute(task: TaskSpec) -> None:
        nonlocal active, peak
        async with semaphore:
            active += 1
            peak = max(peak, active)
            try:
                async with asyncio.timeout(task.timeout):
                    await asyncio.sleep(task.delay)
                    results[task.task_id] = TaskResult(task.task_id, "success", "done")
            except TimeoutError:
                results[task.task_id] = TaskResult(task.task_id, "error", error="timeout")
            finally:
                active -= 1

    # TaskGroup propagates parent cancellation and waits for child cleanup.
    async with asyncio.timeout(total_timeout):
        async with asyncio.TaskGroup() as group:
            for task in tasks:
                group.create_task(execute(task), name=f"learning-task:{task.task_id}")
    return [results[task_id] for task_id in ids], peak


async def main() -> None:
    specs = [TaskSpec("first", 0.03, 0.2), TaskSpec("slow", 0.1, 0.02), TaskSpec("last", 0.01, 0.2)]
    results, peak = await run_tasks(specs)
    print(json.dumps({"results": [asdict(item) for item in results], "peak_concurrency": peak}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
