---
title: 工具注册与执行
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 3h
prerequisites:
  - 04-agent-fundamentals/02-agent-loop/01-agent-loop-basics.md
tags: [Python, agent-core]
status: not_started
---

# 工具注册与执行

## 1. 学习目标

- 能解释工具注册与执行的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

工具是受控业务能力，不是模型生成任意 Python 的入口。

## 3. 核心知识点

描述功能、输入、输出、副作用、超时、权限与重试策略；未知工具拒绝。

## 4. Python 代码实践

从[可运行机制示例](../examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

进阶实战：[安全 Tool Calling 执行层 P0 Lab](tool-calling-p0-lab.md)，把 Schema、身份、租户、审批、幂等与审计串成执行链。


### 练习一：最小实现

实现 calculator 与只读检索工具；为读文件工具限定根目录，写/数据库工具先设计审批与最小权限。

### 练习二：失败与边界

未知工具、路径穿越、额外字段、危险算式、超长输出与同 ID 不同参数。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

工具描述就能阻止越权吗？不能，必须在执行层检查真实身份与能力。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
