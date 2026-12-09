"""可追踪来源的词法检索基线，不是 BM25 或向量数据库。"""

import json
import re
from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class Document:
    source_id: str
    tenant_id: str
    title: str
    text: str
    version: int = 1
    deleted: bool = False


@dataclass(frozen=True)
class Hit:
    source_id: str
    title: str
    version: int
    text: str
    score: int


def tokenize(text: str) -> set[str]:
    english = set(re.findall(r"[a-z0-9_]+", text.lower()))
    chinese: set[str] = set()
    for run in re.findall(r"[\u4e00-\u9fff]+", text):
        chinese.update(run[i : i + 2] for i in range(len(run) - 1))
        if len(run) == 1:
            chinese.add(run)
    return english | chinese


def retrieve(query: str, documents: list[Document], tenant_id: str, k: int = 3) -> list[Hit]:
    if not tenant_id or type(k) is not int or k < 1:
        raise ValueError("tenant_id and a positive k are required")
    terms = tokenize(query)
    if not terms:
        return []
    latest: dict[str, Document] = {}
    for doc in documents:
        if doc.tenant_id != tenant_id:
            continue
        previous = latest.get(doc.source_id)
        if previous is None or doc.version > previous.version:
            latest[doc.source_id] = doc
    hits = []
    for doc in latest.values():
        # A tombstone in the latest version must not resurrect an older document.
        if doc.deleted:
            continue
        score = len(terms & tokenize(doc.title + " " + doc.text))
        if score:
            hits.append(Hit(doc.source_id, doc.title, doc.version, doc.text, score))
    return sorted(hits, key=lambda hit: (-hit.score, hit.source_id))[:k]


def main() -> None:
    docs = [
        Document("guide", "team-a", "Agent 工具", "工具调用前必须检查权限和参数。"),
        Document("async", "team-a", "Python 并发", "asyncio 支持协程并发和任务取消。"),
        Document("private", "team-b", "Agent 工具", "另一个租户的私有资料。"),
    ]
    hits = retrieve("Agent 工具权限", docs, "team-a")
    print(json.dumps({"status": "found" if hits else "unknown", "citations": [asdict(hit) for hit in hits]}, ensure_ascii=False, indent=2))
    print("本示例仅演示词法候选、租户过滤与来源，不生成 LLM 答案。")


if __name__ == "__main__":
    main()
