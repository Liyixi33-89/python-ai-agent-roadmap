---
title: P1 方向选学实施指南
stage: roadmap
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Roadmap, P1, Specialization]
status: not_started
---

# P1 方向选学实施指南

P1 是在单 Agent P0 主线完成后，根据目标产品或岗位选择的专题，不要求全量完成。选择标准是“真实需求 + 可测量收益 + 可控风险”，而不是追逐框架数量。

## P1 专题路线与最小产出

| 方向 | 适用条件 | 最小实践产出 | 不应提前做 |
|---|---|---|---|
| Advanced RAG / Hybrid / Rerank | 纯向量检索的召回或排序有可测量短板 | 固定评测集上的 BM25、向量、混合、重排消融报告 | 没有 baseline 就叠加复杂检索 |
| PydanticAI | 需要类型安全、依赖注入、结构化结果 | 类型化 Agent + 失败校验测试 | 用框架掩盖工具权限边界 |
| LlamaIndex | 数据连接、索引和 RAG 工作流是核心 | ingestion/index/query pipeline 与离线评测 | 把框架默认检索分数当业务质量 |
| MCP 深入 | 需要跨客户端/服务暴露工具 | Server + Client + transport + auth 测试 | 暴露未授权的本地文件/命令工具 |
| Multi-Agent | 任务确需并行专家、隔离上下文或独立权限 | 单 Agent baseline 对照一种协作拓扑 | 为“多 Agent”而拆分，造成通信成本 |
| Browser Agent | 有授权网页自动化业务 | Playwright 测试环境、域名白名单、动作审计 | 在真实账户上无审批执行写操作 |
| Coding Agent | 需要自动改代码并验证 | 隔离工作区、diff 审核、测试和回滚 | 直接运行不可信仓库脚本 |
| Computer Use | DOM/API 无法满足桌面自动化需求 | 虚拟桌面、动作范围限制、人工确认 | 在个人桌面/真实账号上无隔离运行 |
| Multimodal Agent | 任务输入确有图像/音频/视频 | 模态输入契约、质量评估和隐私策略 | 把多模态当成无损结构化数据 |
| Long-running Agent | 任务跨进程或长时间等待外部事件 | 持久状态、checkpoint、lease、恢复测试 | 只依赖内存任务和单进程生命周期 |
| Agent Benchmark | 需要跨版本比较 Agent 质量 | 固定任务集、重复运行、置信区间/失败分类 | 只报告一次运行的总成功率 |
| 成本优化 | token、工具或推理成本成为瓶颈 | 每任务成本、延迟与质量三维基线 | 只优化 token 而牺牲任务正确性 |

## 选修决策流程

1. 先完成单 Agent P0 验收，保留质量、延迟、成本和安全 baseline。
2. 明确一个产品问题和可量化指标，例如 Recall@10、任务成功率、人工接管率或 p95 延迟。
3. 只选一个最相关 P1 专题，先做最小可运行实验。
4. 用相同数据集、权限和预算与 baseline 对照。
5. 收益不显著或风险不可接受时，记录结论并停止扩展。
6. 对版本敏感的框架/MCP/模型能力，记录官方文档、锁定版本和核验日期。

## P1 完成证据

- 可复现代码、依赖锁定和运行命令。
- 与 P0 baseline 的对照数据，不只展示成功案例。
- 至少覆盖一个失败、权限或恢复场景。
- 记录成本、延迟、质量、安全的取舍。
- 明确哪些能力来自框架，哪些由应用自行实现。
