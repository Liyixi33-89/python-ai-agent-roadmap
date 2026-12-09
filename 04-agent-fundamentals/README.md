---
title: Agent 核心原理
stage: agent-fundamentals
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# Agent 核心原理

## 核心目标

第10～15周，不用框架实现可观察、可恢复、可终止的ReAct执行链。Loop管生命周期，ReAct管反馈决策，Tool Calling承载行动，Planning提供任务图，State保存事实；它们共用一个执行系统。

## 学习顺序与模块

- [基础与架构](01-agent-basics/README.md)
- [循环与终止](02-agent-loop/README.md)
- [ReAct反馈机制](03-react/README.md)
- [工具系统](04-tool-system/README.md)
- [任务规划](05-planning/README.md)
- [状态/检查点](06-state-management/README.md)
- [短期与长期记忆](07-memory/README.md)
- [推理策略与验证](08-reasoning-patterns/README.md)
- [上下文工程](09-context-engineering/README.md)
- [意图/模型/工具路由](10-routing/README.md)
- [权限与护栏](11-guardrails/README.md)
- [任务/工具/轨迹评估](12-agent-evaluation/README.md)

先基本Loop/Tool契约→ReAct V1/V2/V3→State/规划/记忆/上下文→安全/评估。高级Tree-of-Thought按需，不拖延核心交付。

## 阶段项目

[分层 ReAct V1～V3](03-react/react-agent/README.md)，11篇ReAct知识点和3个递进练习；原始[极简Agent](examples/basic_agent.py)保留为入门，不作为完整实现真源。

## 验收

- [ ] 单/多工具协议与ID匹配，参数错误观察后纠正。
- [ ] 最大轮数、预算、时限、工具重试与取消独立受控。
- [ ] 新进程恢复不重置状态/限额，跨owner拒绝，写入幂等差距明确。
- [ ] 轨迹只含公开摘要/调用/结果/状态，不要求私有思维链。
- [ ] 能用固定样本评价成功、无答案、权限/故障与恢复。

[总路线](../00-roadmap/learning-roadmap.md) · [模式索引](../05-agent-design-patterns/README.md)

## P0 实战与阶段验收

- [P0 单 Agent 核心集成验收](p0-core-integration-acceptance.md)
- [安全 Tool Calling 执行层实战](04-tool-system/tool-calling-p0-lab.md)
