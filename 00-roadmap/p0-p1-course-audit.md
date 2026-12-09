---
title: P0 P1 课程逐课审计台账
stage: roadmap
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Roadmap, Audit, Quality]
status: not_started
---

# P0 / P1 课程逐课审计台账

> 本台账是审计计划，不是通过证明。所有课程初始状态均为 `待审计`；不得因为课程存在或模板齐全而标记通过。逐课完成内容审查、代码验证和证据记录后，才可更新状态。

## 审计状态定义

| 状态 | 含义 | 转换条件 |
|---|---|---|
| 待审计 | 尚未逐项核查 | 初始状态 |
| 内容待修 | 概念、边界、示例或练习有缺口 | 修订并复核 |
| 代码待验 | 内容已审，代码尚未实际运行 | 执行命令并记录环境与结果 |
| 验收通过 | 内容、代码、失败场景和验收证据均合格 | 有可复现证据 |
| 阻塞 | 依赖、密钥、外部服务或版本限制导致无法验收 | 记录阻塞原因与替代验证 |

## 逐课审计标准

每门课逐项检查：

1. **正确性**：术语、机制、API、复杂度和安全建议准确；版本敏感内容注明适用版本/核验日期。

2. **完整性**：说明输入输出、核心流程、适用场景、不适用边界、与相邻知识点的职责边界。

3. **代码**：示例能从文档给出的工作目录运行；依赖、环境变量、配置和预期输出明确；不得把 mock 写成真实集成。

4. **失败路径**：至少包含课程相关的非法输入、超时/取消/异常、权限或资源边界中的适用项，并给出断言。

5. **练习**：从最小实现递进到失败场景，要求学习者独立完成，不只复制代码。

6. **验收**：命令可复现，证据包含运行环境、命令、结果、失败样本与未覆盖事项。

7. **路线映射**：先修路径真实存在；指出本课如何支撑 ReAct / RAG / LangGraph / 主项目。

8. **去重**：机制原理只维护一个真源；设计模式/框架课讲权衡并链接，不重复抄写底层机制。

## 优先级口径

- **P0**：主线必备。Python 工程、LLM 基础、RAG 核心、单 Agent 核心机制、安全评估、至少一个框架主线、工程化与一个综合项目。

- **P1**：方向选学。多 Agent、框架广度、进阶检索、浏览器/Computer Use/Coding Agent、多模态和长任务等。

- 项目类 P0 仅要求从项目集合中选一个作为主项目完成，不要求所有项目全部完成。

## 审计统计：152 门课程

- P0：124 门；P1：28 门。

- 当前通过数：0（尚未逐课完成本轮人工/自动审计；不得将目录分类视为验收通过）。

## P0 课程清单

- [ ] `01-python-foundation/01-python-basics.md` — 待审计
- [ ] `01-python-foundation/02-data-structures.md` — 待审计
- [ ] `01-python-foundation/03-functions-decorators.md` — 待审计
- [ ] `01-python-foundation/04-oop.md` — 待审计
- [ ] `01-python-foundation/05-iterators-generators.md` — 待审计
- [ ] `01-python-foundation/06-type-hints.md` — 待审计
- [ ] `01-python-foundation/07-asyncio.md` — 待审计
- [ ] `01-python-foundation/08-httpx.md` — 待审计
- [ ] `01-python-foundation/09-exception-handling.md` — 待审计
- [ ] `01-python-foundation/10-pydantic.md` — 待审计
- [ ] `01-python-foundation/11-package-management.md` — 待审计
- [ ] `01-python-foundation/12-testing-pytest.md` — 待审计
- [ ] `02-llm-foundation/01-llm-basics.md` — 待审计
- [ ] `02-llm-foundation/02-transformer.md` — 待审计
- [ ] `02-llm-foundation/03-tokenization.md` — 待审计
- [ ] `02-llm-foundation/04-context-window.md` — 待审计
- [ ] `02-llm-foundation/05-sampling-parameters.md` — 待审计
- [ ] `02-llm-foundation/06-prompt-engineering.md` — 待审计
- [ ] `02-llm-foundation/07-llm-api.md` — 待审计
- [ ] `02-llm-foundation/08-streaming.md` — 待审计
- [ ] `02-llm-foundation/09-structured-output.md` — 待审计
- [ ] `02-llm-foundation/10-function-calling.md` — 待审计
- [ ] `02-llm-foundation/11-multimodal.md` — 待审计
- [ ] `02-llm-foundation/12-model-routing.md` — 待审计
- [ ] `03-rag/01-rag-fundamentals.md` — 待审计
- [ ] `03-rag/02-document-loading.md` — 待审计
- [ ] `03-rag/03-document-parsing.md` — 待审计
- [ ] `03-rag/04-chunking.md` — 待审计
- [ ] `03-rag/05-embedding.md` — 待审计
- [ ] `03-rag/06-vector-database.md` — 待审计
- [ ] `03-rag/07-vector-search.md` — 待审计
- [ ] `03-rag/08-bm25.md` — 待审计
- [ ] `03-rag/11-query-rewrite.md` — 待审计
- [ ] `03-rag/12-rag-evaluation.md` — 待审计
- [ ] `04-agent-fundamentals/01-agent-basics/01-what-is-agent.md` — 待审计
- [ ] `04-agent-fundamentals/01-agent-basics/02-agent-architecture.md` — 待审计
- [ ] `04-agent-fundamentals/01-agent-basics/03-agent-vs-workflow.md` — 待审计
- [ ] `04-agent-fundamentals/01-agent-basics/04-agent-capabilities.md` — 待审计
- [ ] `04-agent-fundamentals/02-agent-loop/01-agent-loop-basics.md` — 待审计
- [ ] `04-agent-fundamentals/02-agent-loop/02-execution-cycle.md` — 待审计
- [ ] `04-agent-fundamentals/02-agent-loop/03-loop-control.md` — 待审计
- [ ] `04-agent-fundamentals/02-agent-loop/04-termination.md` — 待审计
- [ ] `04-agent-fundamentals/02-agent-loop/05-loop-implementation.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/01-react-basics.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/02-thought-action-observation.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/03-react-execution-flow.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/04-react-prompt.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/05-react-tool-calling.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/06-observation-handling.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/07-error-recovery.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/08-loop-control.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/09-react-implementation.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/10-react-termination.md` — 待审计
- [ ] `04-agent-fundamentals/03-react/11-react-optimization.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/01-tool-basics.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/02-tool-schema.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/03-tool-registration.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/04-tool-selection.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/05-tool-execution.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/06-parallel-tools.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/07-tool-error-handling.md` — 待审计
- [ ] `04-agent-fundamentals/04-tool-system/08-tool-security.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/01-planning-basics.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/02-task-decomposition.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/03-plan-and-execute.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/04-dynamic-planning.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/05-task-replanning.md` — 待审计
- [ ] `04-agent-fundamentals/05-planning/06-plan-validation.md` — 待审计
- [ ] `04-agent-fundamentals/06-state-management/01-agent-state.md` — 待审计
- [ ] `04-agent-fundamentals/06-state-management/02-state-transition.md` — 待审计
- [ ] `04-agent-fundamentals/06-state-management/03-state-persistence.md` — 待审计
- [ ] `04-agent-fundamentals/06-state-management/04-execution-checkpoint.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/01-memory-basics.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/02-short-term-memory.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/03-long-term-memory.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/04-memory-retrieval.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/05-memory-storage.md` — 待审计
- [ ] `04-agent-fundamentals/07-memory/06-memory-management.md` — 待审计
- [ ] `04-agent-fundamentals/08-reasoning-patterns/03-reflection.md` — 待审计
- [ ] `04-agent-fundamentals/08-reasoning-patterns/04-self-correction.md` — 待审计
- [ ] `04-agent-fundamentals/08-reasoning-patterns/05-tree-of-thought.md` — 待审计
- [ ] `04-agent-fundamentals/08-reasoning-patterns/06-reasoning-strategies.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/01-context-basics.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/02-context-construction.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/03-context-window-management.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/04-context-compression.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/05-context-isolation.md` — 待审计
- [ ] `04-agent-fundamentals/09-context-engineering/06-context-optimization.md` — 待审计
- [ ] `04-agent-fundamentals/10-routing/01-intent-routing.md` — 待审计
- [ ] `04-agent-fundamentals/10-routing/02-model-routing.md` — 待审计
- [ ] `04-agent-fundamentals/10-routing/03-tool-routing.md` — 待审计
- [ ] `04-agent-fundamentals/10-routing/04-dynamic-routing.md` — 待审计
- [ ] `04-agent-fundamentals/11-guardrails/01-input-validation.md` — 待审计
- [ ] `04-agent-fundamentals/11-guardrails/02-output-validation.md` — 待审计
- [ ] `04-agent-fundamentals/11-guardrails/03-permission-control.md` — 待审计
- [ ] `04-agent-fundamentals/11-guardrails/04-prompt-injection.md` — 待审计
- [ ] `04-agent-fundamentals/11-guardrails/05-human-approval.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/01-evaluation-basics.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/02-task-success-rate.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/03-tool-call-evaluation.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/04-trajectory-evaluation.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/05-llm-as-judge.md` — 待审计
- [ ] `04-agent-fundamentals/12-agent-evaluation/06-evaluation-datasets.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/01-state.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/02-node-edge.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/03-conditional-routing.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/04-checkpoint.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/05-human-in-the-loop.md` — 待审计
- [ ] `06-agent-frameworks/langgraph/06-streaming.md` — 待审计
- [ ] `06-agent-frameworks/mcp/01-mcp-basics.md` — 待审计
- [ ] `06-agent-frameworks/mcp/02-mcp-server.md` — 待审计
- [ ] `08-agent-engineering/01-fastapi.md` — 待审计
- [ ] `08-agent-engineering/02-postgresql.md` — 待审计
- [ ] `08-agent-engineering/03-redis.md` — 待审计
- [ ] `08-agent-engineering/04-message-queue.md` — 待审计
- [ ] `08-agent-engineering/05-background-tasks.md` — 待审计
- [ ] `08-agent-engineering/06-docker.md` — 待审计
- [ ] `08-agent-engineering/07-observability.md` — 待审计
- [ ] `08-agent-engineering/08-tracing.md` — 待审计
- [ ] `08-agent-engineering/09-retry-timeout.md` — 待审计
- [ ] `08-agent-engineering/10-idempotency.md` — 待审计
- [ ] `08-agent-engineering/11-security.md` — 待审计
- [ ] `08-agent-engineering/12-deployment.md` — 待审计
- [ ] `08-agent-engineering/13-testing.md` — 待审计

## P1 课程清单

- [ ] `03-rag/09-hybrid-search.md` — 待审计
- [ ] `03-rag/10-reranking.md` — 待审计
- [ ] `03-rag/13-advanced-rag.md` — 待审计
- [ ] `06-agent-frameworks/llamaindex/01-index-workflow.md` — 待审计
- [ ] `06-agent-frameworks/llamaindex/02-agent-tools.md` — 待审计
- [ ] `06-agent-frameworks/mcp/03-mcp-client.md` — 待审计
- [ ] `06-agent-frameworks/mcp/04-mcp-transport.md` — 待审计
- [ ] `06-agent-frameworks/pydantic-ai/01-agent.md` — 待审计
- [ ] `06-agent-frameworks/pydantic-ai/02-tools.md` — 待审计
- [ ] `06-agent-frameworks/pydantic-ai/03-dependencies.md` — 待审计
- [ ] `06-agent-frameworks/pydantic-ai/04-structured-output.md` — 待审计
- [ ] `07-multi-agent/01-multi-agent-basics.md` — 待审计
- [ ] `07-multi-agent/02-agent-communication.md` — 待审计
- [ ] `07-multi-agent/03-supervisor.md` — 待审计
- [ ] `07-multi-agent/04-hierarchical-agent.md` — 待审计
- [ ] `07-multi-agent/05-agent-handoff.md` — 待审计
- [ ] `07-multi-agent/06-parallel-agents.md` — 待审计
- [ ] `07-multi-agent/07-shared-memory.md` — 待审计
- [ ] `07-multi-agent/08-conflict-resolution.md` — 待审计
- [ ] `07-multi-agent/09-multi-agent-evaluation.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/01-browser-agent.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/02-computer-use.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/03-coding-agent.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/04-multimodal-agent.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/05-agent-sandbox.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/06-long-running-agent.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/07-cost-optimization.md` — 待审计
- [ ] `07-multi-agent/advanced-systems/08-agent-benchmark.md` — 待审计

## 单课审计记录模板

复制以下条目到课程审计记录或周报：

```text
课程路径：
审计日期：
适用 Python / 框架版本：
概念正确性：PASS / FIX / BLOCKED（证据：）
输入输出与边界：PASS / FIX / BLOCKED（证据：）
代码命令与运行结果：PASS / FIX / BLOCKED（环境：）
失败场景测试：PASS / FIX / BLOCKED（样本：）
练习与验收：PASS / FIX / BLOCKED（证据路径：）
先修与项目映射：PASS / FIX / BLOCKED（说明：）
重复内容/单一真源：PASS / FIX / BLOCKED（链接：）
遗留问题：
最终状态：待审计 / 内容待修 / 代码待验 / 验收通过 / 阻塞
```
