---
title: Router 模式选型
stage: agent-design-patterns
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# Router 模式选型

## 唯一机制入口

[原理与实现](../04-agent-fundamentals/10-routing/01-intent-routing.md)。本页只负责选型、组合与取舍，不维护第二份机制讲义或执行循环。

## 何时采用

有限能力、不同类型需要不同流程。

## 何时不采用

只有单一任务类型。

## 接口与边界

路由枚举、未知回退与不扩权。输入、产物、失败、恢复与预算按上述真源验证。优先确定性步骤，自主程度只增加到任务所需。

## 实战与验收

- [ ] 同一任务分别运行基线与候选模式。
- [ ] 报告成功率、工具错误、费用/延迟与恢复/安全负例。
- [ ] 记录采用或回退决策；不要因使用框架就宣称可靠。

[模式总入口](README.md)
