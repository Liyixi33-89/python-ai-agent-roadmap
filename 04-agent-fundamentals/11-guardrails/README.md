---
title: 权限与安全护栏
stage: agent-fundamentals
kind: index
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# 权限与安全护栏

## 模块目标

把本模块接入同一套 ReAct 执行内核，不维护孤立的工具/状态/Loop 实现。

## 学习顺序

| 知识点 | 范围 |
|---|---|
| [输入验证](01-input-validation.md) | 原理与局部练习 |
| [输出验证](02-output-validation.md) | 原理与局部练习 |
| [权限控制](03-permission-control.md) | 原理与局部练习 |
| [提示注入防线](04-prompt-injection.md) | 原理与局部练习 |
| [人工审批绑定](05-human-approval.md) | 原理与局部练习 |

## 实践与验收

- [ ] 完成课程适用练习与负例。
- [ ] 对应到[分层示例](../03-react/react-agent/main.py)与公开轨迹。
- [ ] 记录真实集成差距，不将标准库假模型当生产实现。

[核心总入口](../README.md)
