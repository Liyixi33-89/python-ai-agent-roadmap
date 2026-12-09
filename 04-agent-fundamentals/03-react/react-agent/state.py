"""本地检查点：仅支持单个执行者；生产需租约或 CAS。"""

from contextlib import contextmanager
from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
import sqlite3
import time


@dataclass
class State:
    run_id: str
    owner: str
    task: str
    mode: str
    max_rounds: int
    budget: int
    deadline: float
    schema_version: int = 1
    phase: str = "deciding"
    rounds: int = 0
    fixture_tokens: int = 0
    messages: list[dict] = field(default_factory=list)
    pending: dict | None = None
    attempted: int = 0
    call_ids: list[str] = field(default_factory=list)
    events: list[dict] = field(default_factory=list)
    reason: str | None = None
    answer: str | None = None

    def event(self, kind: str, **data) -> None:
        self.events.append({"event_id": len(self.events) + 1, "type": kind, "round": self.rounds, **data})

    def finish(self, reason: str, answer: str | None = None) -> None:
        self.phase, self.reason, self.answer = "terminal", reason, answer
        self.event("terminated", reason=reason)

    def to_json(self) -> str:
        return json.dumps(asdict(self), ensure_ascii=False, allow_nan=False)

    @classmethod
    def from_json(cls, payload: str) -> "State":
        try:
            data = json.loads(payload)
            if data.get("schema_version") != 1:
                raise ValueError("unsupported state schema")
            state = cls(**data)
            if state.phase not in {"deciding", "pending", "paused", "terminal"}:
                raise ValueError("invalid state phase")
            if not isinstance(state.messages, list) or not isinstance(state.events, list):
                raise ValueError("invalid state history")
            if state.rounds < 0 or state.fixture_tokens < 0 or state.max_rounds < 1 or state.budget < 1:
                raise ValueError("invalid state counters")
            if state.phase == "pending" and not isinstance(state.pending, dict):
                raise ValueError("missing pending call")
            return state
        except (TypeError, KeyError, AttributeError, json.JSONDecodeError) as exc:
            raise ValueError("invalid state snapshot") from exc


class SQLiteStore:
    @contextmanager
    def transaction(self):
        connection = sqlite3.connect(self.path)
        try:
            with connection:
                yield connection
        finally:
            connection.close()

    def __init__(self, path: Path) -> None:
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.transaction() as connection:
            connection.execute("CREATE TABLE IF NOT EXISTS runs (run_id TEXT PRIMARY KEY, owner TEXT NOT NULL, snapshot TEXT NOT NULL)")

    def create(self, state: State) -> None:
        try:
            with self.transaction() as connection:
                connection.execute("INSERT INTO runs VALUES (?, ?, ?)", (state.run_id, state.owner, state.to_json()))
        except sqlite3.IntegrityError as exc:
            raise ValueError("run already exists; use resume") from exc

    def save(self, state: State) -> None:
        with self.transaction() as connection:
            changed = connection.execute("UPDATE runs SET snapshot=? WHERE run_id=? AND owner=?", (state.to_json(), state.run_id, state.owner)).rowcount
            if changed != 1:
                raise PermissionError("run unavailable for owner")

    def load(self, run_id: str, owner: str) -> State:
        with self.transaction() as connection:
            row = connection.execute("SELECT snapshot FROM runs WHERE run_id=? AND owner=?", (run_id, owner)).fetchone()
        if row is None:
            raise PermissionError("run unavailable for owner")
        state = State.from_json(row[0])
        if state.run_id != run_id or state.owner != owner:
            raise ValueError("snapshot identity mismatch")
        return state


def new_state(run_id: str, owner: str, task: str, mode: str, max_rounds: int, budget: int, timeout: float) -> State:
    if not all(isinstance(value, str) and value.strip() for value in (run_id, owner, task)) or len(task) > 4000:
        raise ValueError("run_id, owner and bounded task required")
    if mode not in {"v1", "v2", "v3"} or type(max_rounds) is not int or max_rounds < 1 or type(budget) is not int or budget < 1 or not 0 < timeout < 86400:
        raise ValueError("invalid run limits")
    state = State(run_id, owner, task, mode, max_rounds, budget, time.time() + timeout)
    state.messages.append({"role": "user", "content": task})
    state.event("created", mode=mode)
    return state
