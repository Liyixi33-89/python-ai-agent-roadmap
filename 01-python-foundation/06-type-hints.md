---
title: 类型提示与 Protocol
stage: python-foundation
kind: lesson
level: beginner
estimated_time: 2h
prerequisites:
  - 01-python-foundation/04-oop.md
tags: [Python, python-foundation]
status: not_started
---

# 类型提示与 Protocol

## 1. 学习目标

- 能解释类型提示与 Protocol的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

类型提示帮助静态检查但不自动校验外部 JSON。Protocol 表达结构化接口，Generic 表达容器与返回值之间的类型关系。

## 3. 核心知识点

使用 union、TypedDict 与 Protocol 描述模型消息、用量和客户端；将 Any 隔离在外部输入边界，解析后收窄。

## 4. Python 代码实践

从[可运行机制示例](examples/async_tasks.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 01-python-foundation/examples/async_tasks.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

定义异步 ModelClient Protocol，并以 FakeClient 替换真实客户端；给任务结果定义泛型类型而非统一 Any。

### 练习二：失败与边界

传入错误字段类型，分别说明静态检查可发现什么与运行时必须校验什么。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

写了 int 为什么字符串仍能传入？Python 不强制类型提示，需要运行时验证。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#python)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
