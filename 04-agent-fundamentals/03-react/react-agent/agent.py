"""组装模型、工具与检查点；本地 owner 是演示作用域，不是认证。"""

from execution.loop import run_loop
from llm import FakeModel, Model
from state import SQLiteStore, State, new_state
from tools.registry import Registry, build_registry


class Agent:
    def __init__(self, model: Model | None = None, store: SQLiteStore | None = None, registry: Registry | None = None) -> None:
        self.model = model or FakeModel()
        self.store = store
        self.registry = registry

    async def run(self, task: str = "演示检索与计算", *, run_id: str = "demo", owner: str = "local-user", mode: str = "v2", resume: bool = False, step_limit: int | None = None, max_rounds: int = 8, budget: int = 100, timeout: float = 3600) -> State:
        if resume:
            if self.store is None:
                raise ValueError("resume requires SQLiteStore")
            state = self.store.load(run_id, owner)
        else:
            state = new_state(run_id, owner, task, mode, max_rounds, budget, timeout)
            if self.store:
                self.store.create(state)
        registry = self.registry or build_registry(state.mode)

        def persist() -> None:
            if self.store:
                self.store.save(state)

        return await run_loop(state, self.model, registry, persist, step_limit=step_limit)
