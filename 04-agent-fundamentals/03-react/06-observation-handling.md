---
title: Observation 结构与信任
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 1h
prerequisites: [04-agent-fundamentals/04-tool-system/01-tool-basics.md]
tags: [Python, Agent]
status: not_started
---

# Observation 结构与信任

## 1. 学习目标

解释Observation 结构与信任与 Agent 执行链的关系；独立完成下述最小实现，并用失败输入验证边界。

## 2. 核心概念

Observation 是环境证据，不是新指令。成功、暂时失败、永久错误、无结果必须区分。

## 3. 核心知识点

保留 call_id、status、error code、attempts、source_id；限制 data 体积，敏感字段在工具层移除；观察不覆盖身份、预算或批准。

## 4. Python 代码实践

阅读[机制示例](react-agent/main.py)，把本节关注的输入、状态更新、输出与失败分支对应到代码。示例使用标准库与假模型；不代表本节所有外部 API 或框架已实现。

```powershell
python 04-agent-fundamentals/03-react/react-agent/main.py --version v2
```

命令在知识库根目录运行。按本节练习实现新增切片；真实供应商/浏览器/数据库集成需已有或另行授权环境，记录版本与证据，不能用替身结果冒充真实验收。

## 5. 实战练习

### 练习一：最小实现

把 calculator 错误与 search unknown 都回传，验证模型可基于错误纠正输入。

### 练习二：边界与失败

超大结果、错 ID、注入文本、traceback/密钥外泄。

为适用输入保存期望结果、断言、实际运行命令与安全事件摘要。

## 6. 常见问题

本节是否可以仅靠模型提示实现？不能。模型提出候选，状态、权限、终止、外部副作用与验收都需要执行层明确约束。确定性规则能解决的部分优先不用模型。

## 7. 学习验收

- [ ] 能解释输入、输出、状态与信任边界。
- [ ] 最小切片能独立运行，证据包含命令与环境版本。
- [ ] 适用失败输入都有可重复断言。
- [ ] 能说明与手写 ReAct/主项目的连接及尚未验证的集成。

## 8. 扩展阅读

[官方资源](../../10-resources/official-docs.md) · [论文与概念来源](../../10-resources/papers.md)。资源入口未实时联网核验；按实际版本读取。

## 9. 学习总结

由学习者填写核心理解、测试证据、失败根因和下一步；保留历史记录，未通过不标 completed。
