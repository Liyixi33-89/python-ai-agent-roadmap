---
title: Pydantic 数据校验
stage: python-foundation
kind: lesson
level: beginner
estimated_time: 2h
prerequisites:
  - 01-python-foundation/06-type-hints.md
tags: [Python, python-foundation]
status: not_started
---

# Pydantic 数据校验

## 1. 学习目标

- 能解释Pydantic 数据校验的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Pydantic 将不可信输入转换为有类型的数据并生成 JSON Schema；默认转换与严格模式语义不同。

## 3. 核心知识点

学习 BaseModel、Field、model_validate、model_dump 与校验器；工具边界拒绝额外字段，区分缺失、null 与默认值。

## 4. Python 代码实践

从[可运行机制示例](examples/async_tasks.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 01-python-foundation/examples/async_tasks.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计 TaskInput 的 task_id、timeout、工具参数契约；使用已有或另行授权的 Pydantic 环境实现，不把静态 dataclass 当运行时验证。

### 练习二：失败与边界

覆盖负超时、未知字段、错误类型、缺失必填与超大输入。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

自动把字符串转数字好吗？外部业务表单可允许，权限和工具执行参数通常应明确严格模式。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#python)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
