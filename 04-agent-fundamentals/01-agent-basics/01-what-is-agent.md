---
title: Agent 与工作流边界
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 02-llm-foundation/10-function-calling.md
tags: [Python, agent-core]
status: not_started
---

# Agent 与工作流边界

## 1. 学习目标

- 能解释Agent 与工作流边界的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Agent 在环境中感知、决策、行动并依据反馈更新状态。自主性是程度，不是是否使用某个框架。

## 3. 核心知识点

比较单次 LLM、固定工作流和自主工具循环；任务成功由外部验收而非模型自述决定。

## 4. Python 代码实践

从[可运行机制示例](../examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

为知识库应用区分检索工作流与工具 Agent，列出必须由程序执行的判断。

### 练习二：失败与边界

对无需模型的计算或审批不要委托模型自由决定。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

用了 LLM 就是 Agent 吗？不是，单次生成也可以只是普通服务。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
