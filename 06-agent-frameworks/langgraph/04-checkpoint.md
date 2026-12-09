---
title: 检查点与恢复
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 3h
prerequisites:
  - 06-agent-frameworks/langgraph/03-conditional-routing.md
tags: [Python, agent-frameworks]
status: not_started
---

# 检查点与恢复

## 1. 学习目标

- 能解释检查点与恢复的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Checkpointer 持久化图状态用于恢复；它不自动确保外部 API 或数据库写操作只执行一次。

## 3. 核心知识点

按 tenant/user/thread 隔离存储和授权；定义保留期限与版本迁移；持久化副作用幂等键，恢复重新校验身份和权限。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

选一个持久后端，运行中断→重启→恢复实验；在写入后检查点前注入崩溃，验证去重。

### 练习二：失败与边界

同 thread_id 跨租户访问、Schema 变更、重复恢复、密钥落入快照。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

内存 checkpointer 可生产吗？只能演示；进程重启丢失且不解决跨实例一致性。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#langgraph)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
