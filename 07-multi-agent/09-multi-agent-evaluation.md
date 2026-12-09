---
title: Agent 轨迹评估
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 07-multi-agent/advanced-systems/06-long-running-agent.md
  - 03-rag/12-rag-evaluation.md
tags: [Python, advanced-agent]
status: not_started
---

# Agent 轨迹评估

## 1. 学习目标

- 能解释Agent 轨迹评估的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

任务成功率必须按外部需求判定；轨迹评估关注工具正确性、权限、恢复和预算，而不是推理文字长度。

## 3. 核心知识点

冻结数据集、模型配置与版本；统计成功率、工具错误率、成本、P50/P95、审批与越权负例。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

输出单/多 Agent 对比报告与采用决策，人工复核失败样本并列出置信不足的结论。

### 练习二：失败与边界

评测只选成功任务、裁判偏好长回答、工具越权但答案正确、费用未计重试。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

成功率越高就一定上线吗？还必须满足安全、成本、延迟和运维门槛。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
