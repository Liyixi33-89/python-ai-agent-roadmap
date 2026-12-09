---
title: 输出验证与失败恢复
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/pydantic-ai/03-dependencies.md
  - 02-llm-foundation/09-structured-output.md
tags: [Python, agent-frameworks]
status: not_started
---

# 输出验证与失败恢复

## 1. 学习目标

- 能解释输出验证与失败恢复的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

结构化返回经解析、类型与业务验证；验证失败可有限修复，但必须保留原始错误与预算。

## 3. 核心知识点

定义 status/text/citations，核验引用 ID 存在且有访问权限；拒答是正常业务状态，不强迫输出答案。

## 4. Python 代码实践

从[可运行机制示例](../../02-llm-foundation/examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

实现输出 validator，针对坏字段与虚构来源创建稳定测试，记录修复前后费用。

### 练习二：失败与边界

反复修复、不支持 Schema、非法引用、模型拒答与截断。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

校验通过是否等于回答可靠？不，结构、来源真实性与内容忠实度分别验收。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#pydanticai)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
