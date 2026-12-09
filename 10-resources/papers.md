---
title: 论文与概念来源
stage: resources
kind: resource
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# 论文与概念来源

## 阅读原则

先复现机制，再读论文中的问题、方法、评估与限制。以下为可识别论文入口，未实时联网核验；不把论文结果直接当当前系统指标。

| 论文 | 来源 | 阅读重点 |
|---|---|---|
| ReAct: Synergizing Reasoning and Acting in Language Models | [arXiv 2210.03629](https://arxiv.org/abs/2210.03629) | 行动/观察反馈与任务评测，不要求产品记录私有思维链 |
| Retrieval-Augmented Generation for Knowledge-Intensive NLP Tasks | [arXiv 2005.11401](https://arxiv.org/abs/2005.11401) | 检索与生成分离及评估边界 |
| Tree of Thoughts: Deliberate Problem Solving with Large Language Models | [arXiv 2305.10601](https://arxiv.org/abs/2305.10601) | 外部候选探索、分支预算与限制 |
| SWE-bench: Can Language Models Resolve Real-World GitHub Issues? | [arXiv 2310.06770](https://arxiv.org/abs/2310.06770) | 编码任务环境、测试证据与基准局限 |
| WebArena: A Realistic Web Environment for Building Autonomous Agents | [arXiv 2307.13854](https://arxiv.org/abs/2307.13854) | 浏览器任务可复现环境和成功判定 |

## 笔记

记录版本、访问日期、假设、数据集、核心机制、失败样本、你自己的复现实验。只读摘要不能算课程实现或基准通过。

[官方资料](official-docs.md)
