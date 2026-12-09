---
title: 多 Agent 取舍
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/langgraph/04-checkpoint.md
tags: [Python, advanced-agent]
status: not_started
---

# 多 Agent 取舍

## 1. 学习目标

- 能解释多 Agent 取舍的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

多 Agent 通过角色拆分与上下文隔离解决任务，但增加通信、延迟、成本与失败面。固定流水线不一定需要自主协作。

## 3. 核心知识点

先建单 Agent 基线，再比较两角色方案；每个角色明确输入、输出与权限，限制总预算和往返次数。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

将研究拆成资料员与审核员，使用同一数据集比较质量、费用、P95 延迟。

### 练习二：失败与边界

角色互相反复转交、结果矛盾、资料重复采集和预算膨胀。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

五个角色比两个强吗？不一定，按可测收益选择最少角色。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
