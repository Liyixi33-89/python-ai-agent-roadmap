"""运行 V1/V2/V3；V3 使用显式本地 SQLite 文件。"""

import argparse
import asyncio
from dataclasses import asdict
import json
from pathlib import Path

from agent import Agent
from state import SQLiteStore


async def main() -> None:
    parser = argparse.ArgumentParser(description="离线 ReAct 示例（不调用真实模型）")
    parser.add_argument("--version", choices=("v1", "v2", "v3"), default="v2")
    parser.add_argument("--db", type=Path)
    parser.add_argument("--run-id", default="demo")
    parser.add_argument("--owner", default="local-user")
    parser.add_argument("--resume", action="store_true")
    parser.add_argument("--step-limit", type=int)
    args = parser.parse_args()
    if (args.version == "v3" or args.resume) and args.db is None:
        parser.error("V3/恢复需要 --db 显式本地检查点路径")
    store = SQLiteStore(args.db) if args.db else None
    state = await Agent(store=store).run(mode=args.version, run_id=args.run_id, owner=args.owner, resume=args.resume, step_limit=args.step_limit)
    print(json.dumps(asdict(state), ensure_ascii=False, indent=2))
    print("假模型/fixture 用量；SQLite 仅单执行者演示，未实现生产认证、写幂等或沙箱。")


if __name__ == "__main__":
    asyncio.run(main())
