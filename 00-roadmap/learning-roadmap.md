---
title: 完整学习路线
stage: roadmap
kind: guide
level: beginner
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# 完整学习路线

## 定位与五层体系

目标是独立负责 AI Agent 业务切片，而不是学习某个框架。L1 基础层=Python/LLM/RAG；L2 核心层=Loop/ReAct/Tool/Planning/State/Memory/Context；L3 架构层=Patterns/Frameworks；L4 高级层=Multi-Agent/Browser/Coding/Multimodal/Long-running；L5 工程层=服务/持久化/队列/安全/部署/评估。

能力矩阵中的 L1～L3 是熟练度，和上面 L1～L5 的知识层级不是同一概念。

## 36 周主线与交付门

| 周次 | 阶段 | 交付 | 验收重点 |
|---|---|---|---|
| 1～3 | [Python 工程基础](../01-python-foundation/README.md) | 异步任务执行器 | 类型/数据校验、受限并发、超时取消与测试 |
| 4～6 | [LLM 基础与应用](../02-llm-foundation/README.md) | 统一模型服务 | 流式、结构化、调用 ID、用量/重试/能力与授权真实冒烟 |
| 7～9 | [RAG 知识系统](../03-rag/README.md) | 有引用的知识库 | 解析/生命周期、BM25/向量、ACL、引用/拒答与固定评测集 |
| 10～15 | [Agent 核心原理](../04-agent-fundamentals/README.md) | 手写 ReAct V1～V3 | Loop/ReAct/Tool/State 串联，恢复、错误、预算与轨迹 |
| 16～18 | [设计模式](../05-agent-design-patterns/README.md) | 多模式工作流 | 选型/组合/消融，原理唯一真源，不维护重复机制 |
| 19～22 | [框架与 MCP](../06-agent-frameworks/README.md) | LangGraph 持久系统 | 检查点、审批、结构化与授权只读 MCP 接入 |
| 23～26 | [多 Agent 与高级自动化](../07-multi-agent/README.md) | 多角色系统与受控自动化切片 | 通信/冲突/隔离，Browser/Coding/Long-running 的实际环境证据 |
| 27～29 | [生产工程](../08-agent-engineering/README.md) | 可部署服务 | 身份/租户、队列、持久幂等、Trace、取消/恢复、安全与运维 |
| 30～36 | [综合项目](../09-projects/README.md) | 一个完整 Agent MVP | 需求映射、授权真实端到端、质量/费用/恢复与上线差距 |

## 必学与选修边界

具体课程级别与专题选修规则见 [课程优先级与选修边界](course-priority.md)。主线 P0 必学内容不能仅凭阅读跳过；已有经验者可通过独立实操、测试和项目证据申请免修。多 Agent、Browser、Computer Use 等方向不要求全部深入，按目标项目选择。

## 工时与选修

每周 10～15 小时，36 周共 360～540h。知识点工时是局部阅读/练习，不含完整阶段集成；每周阅读约3h、实现5～8h、测试复盘2～4h。30 周压缩版适合已有 Python/后端经验者，经阶段验收跳过已有能力；从零按36周，不保证在日历到期自动成为生产工程师。

以一个知识库/研究主项目持续演进；LlamaIndex、Tree-of-Thought、Computer Use、多模态生产按需求选修。Browser/Coding/Long-running 优先选至少一个真实环境切片，不能四周同时深入所有自动化方向。综合阶段只完整交付一个产品，其余项目作为扩展。

## 机制主线

LLM API → Tool Calling → Loop 生命周期 → ReAct 行动/观察 → State 更新/检查点 → 错误恢复与预算 → Planning/Memory/Context → Pattern 选型 → Framework → 多角色/长任务 → 服务与真实评估。

[先修关系](prerequisites.md) 列出主线；元数据记录最小依赖，导航学习顺序不替代依赖校验。ReAct 的 Thought 是概念，不要求展示完整私有推理；公开轨迹记录工具、结果、摘要与状态。

## 贯穿全程

第一周开始测试与安全数据处理，第四周开始真实调用/假模型区分与用量计量，第七周开始 ACL/引用/删除，第十周开始工具边界/预算/恢复。框架和Checkpointer不自动保证副作用幂等或权限。商业上线另需身份、隔离、配额、数据政策与运维验收。

## 兼容与完成口径

[迁移表](migration-v2.md) 记录旧入口到新入口；既有学习状态与日志不清空，新扩展能力需另行验证。资料准备、离线测试、真实集成与商业上线是四种不同结果。缺环境登记阻塞，未通过不能标 completed。
