---
title: 执行控制与幂等
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 3h
prerequisites:
  - 04-agent-fundamentals/09-context-engineering/01-context-basics.md
  - 04-agent-fundamentals/11-guardrails/03-permission-control.md
  - 04-agent-fundamentals/08-reasoning-patterns/03-reflection.md
tags: [Python, agent-core]
status: not_started
---

# 执行控制与幂等

## 1. 学习目标

- 能解释执行控制与幂等的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

控制必须覆盖整个任务而非只限制单次 API；恢复不能重置轮数、费用或任务截止时间。

## 3. 核心知识点

最大轮数、总截止时间、每工具超时、工具尝试数、测试 Token 预留分别计量；取消传播并保存可恢复状态。

## 4. Python 代码实践

从[可运行机制示例](../examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

扩展示例的终止结果，设计 pending/running/succeeded/failed/cancelled 状态与写入去重表；跨重启验证。

### 练习二：失败与边界

服务超时但写入已完成、检查点恢复重复写、并发花费超限、同步死循环不可被协程取消。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

asyncio.timeout 能停止所有工具吗？只能取消可协作协程；阻塞或 CPU 死循环需可终止进程与隔离。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
