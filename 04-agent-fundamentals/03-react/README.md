---
title: ReAct 反馈执行机制
stage: agent-fundamentals
kind: index
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# ReAct 反馈执行机制

## 模块目标

把本模块接入同一套 ReAct 执行内核，不维护孤立的工具/状态/Loop 实现。

## 学习顺序

| 知识点 | 范围 |
|---|---|
| [ReAct 基本机制](01-react-basics.md) | 原理与局部练习 |
| [决策、行动与观察](02-thought-action-observation.md) | 原理与局部练习 |
| [ReAct 时序与状态](03-react-execution-flow.md) | 原理与局部练习 |
| [ReAct Prompt 与任务契约](04-react-prompt.md) | 原理与局部练习 |
| [ReAct 与工具协议](05-react-tool-calling.md) | 原理与局部练习 |
| [Observation 结构与信任](06-observation-handling.md) | 原理与局部练习 |
| [重试、纠错与重规划](07-error-recovery.md) | 原理与局部练习 |
| [ReAct 循环与上下文控制](08-loop-control.md) | 原理与局部练习 |
| [ReAct V1/V2/V3 分层实现](09-react-implementation.md) | 原理与局部练习 |
| [ReAct 最终回答与拒答](10-react-termination.md) | 原理与局部练习 |
| [ReAct 优化与消融](11-react-optimization.md) | 原理与局部练习 |

## 实践与验收

- [ ] 完成课程适用练习与负例。
- [ ] 对应到[分层示例](react-agent/main.py)与公开轨迹。
- [ ] 记录真实集成差距，不将标准库假模型当生产实现。

[核心总入口](../README.md)
