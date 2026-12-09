---
title: 官方文档入口
stage: resources
kind: resource
level: beginner
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# 官方文档入口

> 以下为官方入口清单，未实时联网核验。使用前核验版本、模型能力、许可证、费用与数据政策。

## python

- [Python 教程](https://docs.python.org/3/tutorial/)、[asyncio](https://docs.python.org/3/library/asyncio.html)：基础、TaskGroup、超时与取消。
- [typing](https://docs.python.org/3/library/typing.html)、[unittest](https://docs.python.org/3/library/unittest.html)：契约与离线测试。
- [Pydantic](https://docs.pydantic.dev/latest/)、[uv](https://docs.astral.sh/uv/)、[HTTPX](https://www.python-httpx.org/)：校验、环境与异步 HTTP。

## llm

- [OpenAI API](https://platform.openai.com/docs/)、[Python SDK](https://github.com/openai/openai-python)：调用、流式、工具与结构化输出。
- [Anthropic 文档](https://docs.anthropic.com/)、[Gemini API](https://ai.google.dev/gemini-api/docs)：验证供应商差异，不假设完全兼容。
- [Hugging Face Transformers](https://huggingface.co/docs/transformers/)：Token、推理与模型能力。

## rag

- [Qdrant](https://qdrant.tech/documentation/)、[Milvus](https://milvus.io/docs)、[Chroma](https://docs.trychroma.com/)：索引、过滤与生命周期，选一种主线。
- [LlamaIndex](https://docs.llamaindex.ai/)：可选 RAG 编排，不替代检索评估。
- [Sentence Transformers](https://www.sbert.net/)：Embedding 与重排机制。

## agent

- 先阅读 [Agent 核心](../04-agent-fundamentals/README.md) 和 [高级系统](../07-multi-agent/README.md)，执行循环不依赖特定框架。
- [模型工具调用文档入口](https://platform.openai.com/docs/)：按实际供应商核验调用 ID、并行调用与错误语义。

## langgraph

- [LangGraph 官方文档入口](https://docs.langchain.com/oss/python/langgraph/overview)：State、路由、持久化、中断与流式；子页面按实际版本查找。
- [LangGraph 仓库](https://github.com/langchain-ai/langgraph)：接口、版本记录与测试。

## pydanticai

- [PydanticAI 官方文档](https://ai.pydantic.dev/)：模型、Tools、Dependencies、输出与测试；按所选版本核验签名。

## mcp

- [MCP 官方文档](https://modelcontextprotocol.io/)、[Python SDK](https://github.com/modelcontextprotocol/python-sdk)：能力协商、Server/Client、传输与安全。
- 本地协议与 HTTP 认证方式分别验证，旧 HTTP+SSE 教程不直接等同 Streamable HTTP。

## advanced

- [Playwright Python](https://playwright.dev/python/)：浏览器上下文、定位、导航、等待和测试；仅在授权站点与环境使用。
- [SWE-bench](https://www.swebench.com/)：Coding Agent 任务环境与基准，不直接套用发布分数。
- [WebArena 仓库](https://github.com/web-arena-x/webarena)：可复现网页任务与成功判断。
- [论文索引](papers.md)：ReAct、RAG、候选探索与编码/浏览器评估来源。
- Computer Use 通过实际供应商文档核验接口与数据政策；不猜测跨供应商通用 API。

## engineering

- [FastAPI](https://fastapi.tiangolo.com/)、[PostgreSQL](https://www.postgresql.org/docs/)、[Redis](https://redis.io/docs/latest/)：API、事务与缓存。
- [Celery](https://docs.celeryq.dev/)、[Dramatiq](https://dramatiq.io/)、[Docker](https://docs.docker.com/)：队列与部署。
- [pytest](https://docs.pytest.org/)、[OpenTelemetry Python](https://opentelemetry.io/docs/languages/python/)、[LangSmith](https://docs.langchain.com/langsmith/)：测试、追踪与评估。
- [OWASP](https://owasp.org/)：Web、API 与生成式 AI 风险，结合项目威胁模型使用。
