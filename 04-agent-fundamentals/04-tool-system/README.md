---
title: 工具系统
stage: agent-fundamentals
kind: index
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# 工具系统

## 模块目标

把本模块接入同一套 ReAct 执行内核，不维护孤立的工具/状态/Loop 实现。

## 学习顺序

| 知识点 | 范围 |
|---|---|
| [工具契约](01-tool-basics.md) | 原理与局部练习 |
| [工具 Schema 与校验](02-tool-schema.md) | 原理与局部练习 |
| [注册表与发现](03-tool-registration.md) | 原理与局部练习 |
| [工具选择与路由](04-tool-selection.md) | 原理与局部练习 |
| [执行器与资源](05-tool-execution.md) | 原理与局部练习 |
| [并行工具调用](06-parallel-tools.md) | 原理与局部练习 |
| [工具错误分类](07-tool-error-handling.md) | 原理与局部练习 |
| [工具权限与沙箱](08-tool-security.md) | 原理与局部练习 |

## 实践与验收

- [ ] 完成课程适用练习与负例。
- [ ] 对应到[分层示例](../03-react/react-agent/main.py)与公开轨迹。
- [ ] 记录真实集成差距，不将标准库假模型当生产实现。

[核心总入口](../README.md)
