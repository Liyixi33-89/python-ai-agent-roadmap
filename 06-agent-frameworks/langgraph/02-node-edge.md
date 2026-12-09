---
title: Node 与 Edge
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/langgraph/01-state.md
tags: [Python, agent-frameworks]
status: not_started
---

# Node 与 Edge

## 1. 学习目标

- 能解释Node 与 Edge的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Node 是状态转换，Edge 决定下一步执行。节点最好是可重放的小步骤，外部副作用单独收口。

## 3. 核心知识点

拆分 model、validate、execute、finalize；明确入口与终点。节点返回局部更新，避免隐式全局变量与原地修改。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

把假模型循环画成图并按所选版本实现，沿用正常/非法工具/限轮测试。

### 练习二：失败与边界

缺终点、节点失败、隐式副作用、重放改变结果。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

所有工具都塞一个节点吗？可做最小版，但审批、重试和可观测边界应独立设计。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#langgraph)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
