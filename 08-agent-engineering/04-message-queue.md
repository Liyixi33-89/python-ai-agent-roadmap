---
title: 任务队列与重投
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 08-agent-engineering/02-postgresql.md
  - 08-agent-engineering/03-redis.md
tags: [Python, engineering]
status: not_started
---

# 任务队列与重投

## 1. 学习目标

- 能解释任务队列与重投的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

队列通常提供至少一次投递，消费者可能重跑；任务状态与业务副作用必须幂等。

## 3. 核心知识点

选择 Celery 或 Dramatiq 一种即可；设计 ACK、重试退避、死信、取消与心跳，不能盲重试所有工具。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

定义 enqueue/claim/complete 契约，在工具完成但 ACK 前注入失败验证去重。

### 练习二：失败与边界

重复投递、worker 崩溃、毒消息、审批超时与任务取消后仍写入。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

队列重试会自动恢复 Agent 吗？不会，需要持久状态和可恢复执行协议。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
