---
title: Function Calling 协议
stage: llm-foundation
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 02-llm-foundation/09-structured-output.md
tags: [Python, llm-development]
status: not_started
---

# Function Calling 协议

## 1. 学习目标

- 能解释Function Calling 协议的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

模型发出工具名、调用 ID 和 JSON 参数建议，真正执行由应用负责。工具结果必须对应原调用 ID 回传。

## 3. 核心知识点

识别文本、单/多工具与最终结果；工具名白名单、严格校验参数、规范错误响应。只有独立只读调用可默认并行。

## 4. Python 代码实践

从[可运行机制示例](examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

用假模型发出 calculator 调用并回传结果；拒绝未知工具与额外参数，记录可审计轨迹。

### 练习二：失败与边界

重复调用 ID、坏参数、多个依赖调用、未知工具与模型一直要求工具。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

模型决定调用意味着批准执行吗？不是，权限、审批和预算由程序决定。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#llm)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
