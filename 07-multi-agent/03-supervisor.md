---
title: Supervisor 调度
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 07-multi-agent/01-multi-agent-basics.md
tags: [Python, advanced-agent]
status: not_started
---

# Supervisor 调度

## 1. 学习目标

- 能解释Supervisor 调度的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Supervisor 分派任务并整合结果；它只能选择预注册角色，不应生成任意执行代码或扩展权限。

## 3. 核心知识点

任务/角色契约、有限路由、完成条件和总预算由程序校验；人工审批不能委托子 Agent 自行批准。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

实现 planner→research→review 的受控调度表，记录每次分派的任务 ID 与产物。

### 练习二：失败与边界

未知角色、无限分派、重复任务与子任务成功但最终需求未满足。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

主 Agent 能看全部数据吗？只提供整合所需信息，按角色最小权限隔离。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
