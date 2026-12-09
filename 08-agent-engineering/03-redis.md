---
title: Redis 缓存与限额
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 1.5h
prerequisites:
  - 08-agent-engineering/02-postgresql.md
tags: [Python, engineering]
status: not_started
---

# Redis 缓存与限额

## 1. 学习目标

- 能解释Redis 缓存与限额的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Redis 可缓存、限流和保存短期状态；关键业务完成状态不能只依赖可能失效的缓存。

## 3. 核心知识点

缓存键包含租户、权限/索引版本与参数；TTL、失效和故障降级明确。并发预算采用原子预留，不先检查后分别扣减。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计缓存与费用预留接口，模拟 Redis 不可用时选择保守拒绝或回数据库。

### 练习二：失败与边界

跨租户缓存、TTL 后重复执行、缓存击穿、并发额度超卖。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

Redis 锁可保证写工具 exactly-once 吗？不，锁过期与进程崩溃仍会重放，需业务幂等。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
