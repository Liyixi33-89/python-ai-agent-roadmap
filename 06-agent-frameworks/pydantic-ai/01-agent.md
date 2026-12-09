---
title: 类型化 Agent
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 04-agent-fundamentals/02-agent-loop/03-loop-control.md
  - 01-python-foundation/10-pydantic.md
tags: [Python, agent-frameworks]
status: not_started
---

# 类型化 Agent

## 1. 学习目标

- 能解释类型化 Agent的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

PydanticAI 以类型化输入输出与依赖组织 Agent；框架负责协议编排，不替代业务权限和预算。

## 3. 核心知识点

阅读所用版本 Agent 与模型配置接口；把结果 Schema 与工具依赖分离，使用假模型/替身做稳定测试。

## 4. Python 代码实践

从[可运行机制示例](../../02-llm-foundation/examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

迁移统一模型示例中的一个问答切片，定义返回契约与最大重试策略。

### 练习二：失败与边界

模型能力不支持结构化、结果错误、依赖缺失与无限重试。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

用了 PydanticAI 就无需测试输出吗？类型校验之外，事实、引用和业务约束仍要测。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#pydanticai)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
