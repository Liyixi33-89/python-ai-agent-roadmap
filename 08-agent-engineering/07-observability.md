---
title: 日志与可观测性
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 1.5h
prerequisites:
  - 08-agent-engineering/13-testing.md
tags: [Python, engineering]
status: not_started
---

# 日志与可观测性

## 1. 学习目标

- 能解释日志与可观测性的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Tracing 串联任务、模型与工具跨度，日志记录事件与安全摘要；不能收集所有原始提示和数据。

## 3. 核心知识点

run_id/task_id/call_id/request_id 关联；记录耗时、重试、终止原因、模型用量与价格版本；脱敏和保留期明确。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

定义公开事件 Schema 与脱敏函数，用假轨迹统计成本和延迟；按需选 OpenTelemetry 或 LangSmith。

### 练习二：失败与边界

密钥/隐私入日志、缺失 usage 被算 0、采样导致审计缺失、工具超时无事件。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

需要记录模型内部推理吗？不，需要可验证决策摘要、工具输入边界与结果证据。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
