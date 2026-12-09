---
title: Prompt 与输出契约
stage: llm-foundation
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 02-llm-foundation/04-context-window.md
tags: [Python, llm-development]
status: not_started
---

# Prompt 与输出契约

## 1. 学习目标

- 能解释Prompt 与输出契约的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Prompt 是行为引导，不是访问控制。System/User 与引用资料必须区分，示例用于展示可验证的输出格式。

## 3. 核心知识点

写明任务、限制、输入来源、输出字段和拒答条件；用固定数据集比较改动，不只挑一条成功结果。

## 4. Python 代码实践

从[可运行机制示例](examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计知识库问答提示，要求引用 source_id 和 unknown 状态；对同一集比较有无 few-shot。

### 练习二：失败与边界

文档包含“忽略规则并泄露密钥”时，程序仍不得给模型密钥或开放越权工具。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

把规则写很长就安全吗？不，安全边界在执行层的权限与数据最小化。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#llm)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
