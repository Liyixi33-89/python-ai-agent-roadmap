---
title: 异常与错误分类
stage: python-foundation
kind: lesson
level: beginner
estimated_time: 1.5h
prerequisites:
  - 01-python-foundation/01-python-basics.md
tags: [Python, python-foundation]
status: not_started
---

# 异常与错误分类

## 1. 学习目标

- 能解释异常与错误分类的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

业务拒绝、可重试的暂时故障与程序错误应分开。异常链保留根因，比把所有错误转成同一句消息更利于定位。

## 3. 核心知识点

定义可追踪错误码；使用 raise ... from ... 保留根因；仅在边界统一映射响应，不捕获 BaseException。

## 4. Python 代码实践

从[可运行机制示例](examples/async_tasks.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 01-python-foundation/examples/async_tasks.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

给执行器区分参数错误、任务超时和执行失败，结果含 task_id、错误码与安全摘要。

### 练习二：失败与边界

检查日志不泄漏输入密钥；取消不被当作普通失败吞掉。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

能否 catch Exception 后永远重试？不能，非法参数和权限错误重试无益且会浪费预算。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#python)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
