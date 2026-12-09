"""工具观察是资料，不授予任何新权限。"""

from dataclasses import asdict, dataclass
import json


@dataclass(frozen=True)
class Observation:
    call_id: str
    status: str
    data: dict | None = None
    error: str | None = None
    attempts: int = 0

    def message(self) -> dict:
        return {"role": "tool", "tool_call_id": self.call_id, "observation": asdict(self)}


def bounded_data(data: dict) -> dict:
    if not isinstance(data, dict):
        raise ValueError("tool result must be an object")
    payload = json.dumps(data, ensure_ascii=False, allow_nan=False)
    if len(payload) > 4000:
        raise ValueError("tool output too large")
    return data
