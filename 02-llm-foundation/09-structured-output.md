---
title: 结构化输出与验证
stage: llm-foundation
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 02-llm-foundation/07-llm-api.md
tags: [Python, llm-development]
status: not_started
---

# 结构化输出与验证

## 1. 学习目标

- 能解释结构化输出与验证的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

JSON 合法不代表符合业务 Schema，符合 Schema 也不保证事实正确。模型原生约束与应用验证应配合。

## 3. 核心知识点

定义字段、枚举、长度与额外字段策略；先解析再校验再做业务检查。限定修复轮数并区分拒答、截断与错误。

## 4. Python 代码实践

从[可运行机制示例](examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

返回 Answer 的 status、text、citations，用固定有效/无效样本验证；拒绝虚构 source_id。

### 练习二：失败与边界

坏 JSON、未知字段、错误枚举、不存在引用、内容截断与模型拒答。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

JSON mode 能保证所有字段吗？通常不能，需能力声明与独立 Schema 验证。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#llm)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
