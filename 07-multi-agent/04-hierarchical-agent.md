---
title: 层级任务与依赖
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 07-multi-agent/06-parallel-agents.md
  - 04-agent-fundamentals/05-planning/01-planning-basics.md
tags: [Python, advanced-agent]
status: not_started
---

# 层级任务与依赖

## 1. 学习目标

- 能解释层级任务与依赖的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

层级任务形成父子关系与依赖图；深度和节点数量不受控会导致任务爆炸。

## 3. 核心知识点

父子预算不能重复计数；限定深度、子任务数、重规划次数；校验依赖无环并继承最小权限。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计任务树，计算可执行节点和未完成依赖；子节点失败时按契约回退或终止。

### 练习二：失败与边界

循环依赖、深层递归、同一任务被多个父节点重复执行、预算重复分配。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

子 Agent 能扩大工具权限吗？不能，权限必须是父授权的子集。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
