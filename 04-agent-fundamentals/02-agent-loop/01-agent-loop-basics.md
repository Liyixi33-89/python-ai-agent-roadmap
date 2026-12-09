---
title: Agent Loop
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 3h
prerequisites:
  - 04-agent-fundamentals/01-agent-basics/01-what-is-agent.md
  - 01-python-foundation/07-asyncio.md
tags: [Python, agent-core]
status: not_started
---

# Agent Loop

## 1. 学习目标

- 能解释Agent Loop的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Loop 定义生命周期：准备上下文→模型候选→校验→执行→观察→状态更新→继续或终止；ReAct 是其中的反馈决策模式。

## 3. 核心知识点

Tool Calling 是行动传输协议，Planning 提供可调整任务图，State 保存循环事实；不要维护五套互不关联实现。

## 4. Python 代码实践

从[可运行机制示例](../examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

运行手写 Agent 示例，替换假模型行为，验证文本完成、一次工具与多轮工具三条路径。

### 练习二：失败与边界

模型不断要求工具、空响应、工具失败、总超时和重复调用 ID。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

何时算完成？执行器按结构化最终响应与终止策略判断，不能只凭一句“完成”。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
