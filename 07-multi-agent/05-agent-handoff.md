---
title: Agent Handoff 与任务交接
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 1.5h
prerequisites:
  - 07-multi-agent/03-supervisor.md
tags: [Python, advanced-agent]
status: not_started
---

# Agent Handoff 与任务交接

## 1. 学习目标

- 能解释 Router 选择角色与 Handoff 转移执行责任的区别。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Handoff 将当前任务或子任务的执行责任移交给预注册角色。交接包包括 task_id、parent_id、版本、必要上下文、产物和权限范围，不共享所有历史或凭据。原 Router 只是决定交给谁，不能代替交接的状态与责任协议。

## 3. 核心知识点

定义交接请求/确认/完成/失败状态，消息按 task_id 与版本去重；子角色权限是父授权的子集。handoff不重新分配总预算、不自动批准写操作。交接失败回退原角色或明确终止，禁止无限相互转交。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

为research→writer设计版本绑定的交接请求与确认，按任务ID去重，限定上下文与权限；失败返回原角色并记录原因。

### 练习二：失败与边界

未知接收角色、交接确认丢失、旧版本产物、重复交接、相互无限转交、权限扩大。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

路由置信分数可靠吗？模型自报分数需校准，不能当权限判定依据。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
