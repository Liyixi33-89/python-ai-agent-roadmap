"""仅查询内置资料；不是网页搜索或真实知识库。"""

import asyncio

NOTES = {"agent": "执行器验证行动，Observation 回传后更新状态并继续决策。", "rag": "先检索授权来源，再生成并验证引用。"}


async def search_notes(query: str) -> dict:
    await asyncio.sleep(0)
    hits = [{"source_id": key, "text": text, "source": "fixture"} for key, text in NOTES.items() if query.lower() in key]
    return {"citations": hits, "found": bool(hits)}
