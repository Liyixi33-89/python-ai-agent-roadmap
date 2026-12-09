---
title: 异步编程与取消
stage: python-foundation
kind: lesson
level: beginner
estimated_time: 3h
prerequisites:
  - 01-python-foundation/06-type-hints.md
  - 01-python-foundation/09-exception-handling.md
tags: [Python, python-foundation]
status: not_started
---

# 异步编程与取消

## 1. 学习目标

- 能解释异步编程与取消的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

协程在 await 处让出事件循环，适合 I/O 并发而非自动加速 CPU 计算。结构化并发把子任务生命周期绑定到父作用域。

## 3. 核心知识点

用 Semaphore 限制并发；TaskGroup 管理取消；asyncio.timeout 定义截止时间。不要吞掉 CancelledError，阻塞 I/O 应移到线程或异步客户端。

## 4. Python 代码实践

从[可运行机制示例](examples/async_tasks.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 01-python-foundation/examples/async_tasks.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

进阶实战：[有界异步任务执行器 P0 Lab](async-task-executor-p0.md)，覆盖并发上限、单任务超时、总 deadline、TaskGroup 取消与输入边界。


### 练习一：最小实现

运行异步示例后改写成任务执行器，记录峰值并发与每项结果；对整个批次设置总截止时间。

### 练习二：失败与边界

一个任务超时、父任务取消、任务失败；确认退出后没有未收尾的子任务。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

有 async 就会并行吗？没有 await 的阻塞调用仍会占住事件循环。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#python)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
