---
title: 反思与纠错边界
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 04-agent-fundamentals/05-planning/01-planning-basics.md
tags: [Python, agent-core]
status: not_started
---

# 反思与纠错边界

## 1. 学习目标

- 能解释反思与纠错边界的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Reflection 根据外部规则检查结果并有限修订；同一模型自评不能证明正确。

## 3. 核心知识点

先做 Schema/来源/计算/测试验证，再辅助模型审阅；限定修订轮次。

## 4. Python 代码实践

从[可运行机制示例](../examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

为研究报告验证引用、数值和需求覆盖，失败时只重做失败部分并重新验收。

### 练习二：失败与边界

模型重复夸赞自己、无限修订、修复引入新错误与费用失控。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

Reviewer Agent 就能保证质量吗？不能，仍需客观指标、独立证据和人工抽样。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
