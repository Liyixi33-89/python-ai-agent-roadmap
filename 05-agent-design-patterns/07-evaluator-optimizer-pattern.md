---
title: Evaluator-Optimizer 模式选型
stage: agent-design-patterns
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# Evaluator-Optimizer 模式选型

## 唯一机制入口

[原理与实现](../04-agent-fundamentals/08-reasoning-patterns/04-self-correction.md)。本页只负责选型、组合与取舍，不维护第二份机制讲义或执行循环。

## 何时采用

有明确外部评价与局部修复。

## 何时不采用

评价本身不可靠或无停止标准。

## 接口与边界

指标先行、有限轮次、失败退回。输入、产物、失败、恢复与预算按上述真源验证。优先确定性步骤，自主程度只增加到任务所需。

## 实战与验收

- [ ] 同一任务分别运行基线与候选模式。
- [ ] 报告成功率、工具错误、费用/延迟与恢复/安全负例。
- [ ] 记录采用或回退决策；不要因使用框架就宣称可靠。

[模式总入口](README.md)
