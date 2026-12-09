---
title: 36 周学习计划
stage: roadmap
kind: guide
level: beginner
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# 36 周学习计划

## 使用规则

第1周从个人实际开工算，不预填完成日期。每周10～15h，正常/边界/故障证据齐全才过阶段门。36周主线，30周压缩只能凭已有能力验收跳过，不能删掉安全/恢复/真实评估。

| 周 | 主题 | 实现范围 | 交付证据 |
|---|---|---|---|
| 1 | [Python语法](../01-python-foundation/README.md) | 数据结构、函数、对象、迭代器 | 可导入模块和纯函数负例 |
| 2 | [类型与契约](../01-python-foundation/README.md) | Protocol、Pydantic、异常、环境 | 静态与运行校验区分，非法输入拒绝 |
| 3 | [异步与HTTP](../01-python-foundation/README.md) | asyncio、HTTPX、取消、pytest | 受限并发、超时、父取消无遗留任务 |
| 4 | [LLM机制](../02-llm-foundation/README.md) | Transformer、Token、上下文、采样 | 能力表与估算/实际用量区别 |
| 5 | [模型服务](../02-llm-foundation/README.md) | Prompt、API、流式与结构化 | 授权真实调用，坏JSON/断流/缺usage负例 |
| 6 | [工具协议与路由](../02-llm-foundation/README.md) | Function Calling、多模态、模型Fallback | 调用ID配对、能力拒绝、授权数据边界 |
| 7 | [入库与索引](../03-rag/README.md) | 加载、解析、切片、Embedding | 来源/哈希/版本、重复入库/删除 |
| 8 | [检索策略](../03-rag/README.md) | 向量、BM25、融合、重排 | ACL先过滤、同集召回与延迟 |
| 9 | [RAG验收](../03-rag/README.md) | 改写、引用、拒答、优化 | 至少20个固定样本，越权/无答案/过期 |
| 10 | [Agent架构与Loop](../04-agent-fundamentals/README.md) | 组件/生命周期、终止与工具契约 | 时序图、执行器与模型职责分离 |
| 11 | [ReAct V1](../04-agent-fundamentals/README.md) | 候选决策、Action、Observation | 单工具、call_id、状态与终止 |
| 12 | [ReAct V2](../04-agent-fundamentals/README.md) | 多工具、Schema、观察、安全 | 检索→计算，非法工具/注入负例 |
| 13 | [ReAct V3](../04-agent-fundamentals/README.md) | 错误重试/纠正、检查点、续跑 | 新进程恢复、限额保留、owner拒绝 |
| 14 | [规划与上下文](../04-agent-fundamentals/README.md) | Planning/Memory/压缩/路由 | DAG校验、记忆撤销、上下文不扩权 |
| 15 | [核心验收](../04-agent-fundamentals/README.md) | Guardrails、轨迹、数据集、结果验证 | 手写完整执行链，预算/取消/恢复负例 |
| 16 | [模式选型](../05-agent-design-patterns/README.md) | ReAct与计划执行，Router | 同集基线与采用/放弃决策 |
| 17 | [并行与编排](../05-agent-design-patterns/README.md) | Parallel、Orchestrator-Worker | 有限并发、父取消、产物验收 |
| 18 | [审核与优化](../05-agent-design-patterns/README.md) | Reflection、Evaluator、人审 | 外部证据、有限修订、动作审批绑定 |
| 19 | [LangGraph建图](../06-agent-frameworks/README.md) | State、Node、Edge、Router | 迁移同一机制与同一回归输入 |
| 20 | [框架恢复](../06-agent-frameworks/README.md) | Checkpointer、中断、Streaming | 跨重启/跨租户、写入幂等边界 |
| 21 | [类型化框架切片](../06-agent-frameworks/README.md) | PydanticAI，LlamaIndex选修 | 一条强类型工具/输出切片，不重写主项目 |
| 22 | [MCP端到端](../06-agent-frameworks/README.md) | Server/Client/传输与认证 | 授权只读调用，断连/坏参数/Origin |
| 23 | [多Agent通信](../07-multi-agent/README.md) | Supervisor、handoff、结构化通信 | 有限角色与最小上下文，单Agent基线 |
| 24 | [并行、记忆、冲突](../07-multi-agent/README.md) | 层级、共享记忆、裁决 | 部分失败、撤销/越权、冲突证据 |
| 25 | [智能自动化](../07-multi-agent/README.md) | Browser/Coding，Computer/媒体选修 | 选一个授权测试环境切片，审批/隔离/停止 |
| 26 | [长任务与基准](../07-multi-agent/README.md) | 续跑、租约、费用、Benchmark | 恢复/成本/成功率，与单Agent同集比较 |
| 27 | [服务与持久化](../08-agent-engineering/README.md) | FastAPI、PostgreSQL、Redis | 认证绑定、任务API、原子预算与状态 |
| 28 | [队列与可观测](../08-agent-engineering/README.md) | 后台任务、Trace、重试、幂等 | 至少一次重投、崩溃窗口、事件审计 |
| 29 | [部署安全](../08-agent-engineering/README.md) | Docker、隔离、运维、评估 | 健康检查、故障降级、备份恢复、费用熔断 |
| 30 | [需求冻结](../09-projects/README.md) | 选择一个主项目与上线边界 | 需求/验收映射、预算与数据政策 |
| 31 | [垂直切片](../09-projects/README.md) | 任务→工具→模型→结果 | 真实授权API与数据库正常路径 |
| 32 | [知识/工具集成](../09-projects/README.md) | 入库/来源/授权/校验 | 删除/越权/无答案负例 |
| 33 | [长任务闭环](../09-projects/README.md) | 队列/检查点/审批/取消 | 重启、重投、不重置预算、不重复副作用 |
| 34 | [质量与费用](../09-projects/README.md) | 固定评测、回归、负载 | 失败样本、P95、费用、策略回退 |
| 35 | [部署演练](../09-projects/README.md) | 迁移/回滚/告警/恢复 | 可复现环境和故障操作手册 |
| 36 | [交付验收](../09-projects/README.md) | 演示、证据与上线差距 | 完整MVP报告，未覆盖条件明确登记 |

## 调整与复盘

每周更新[周报](../11-progress/weekly-report.md)和[缺口](../11-progress/knowledge-gaps.md)。高级方向按项目选，不在4周同时深入所有模块；30～36周只完整交付一个产品。缺授权API或环境记为阻塞，离线示例不是真实集成证据。
