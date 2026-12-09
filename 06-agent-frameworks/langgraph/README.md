---
title: LangGraph 状态工作流
stage: agent-frameworks
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# LangGraph 状态工作流

## 阶段目标

可恢复图保留手写循环的行为测试，审批与副作用恢复单独验证。

## 时间与先修

第 19～20 周。各知识点元数据列出真实先修，脚本可检查依赖。下表工时仅为起步学习与局部练习，完整项目与复盘按总体每周 10～15h 安排。

## 学习顺序

| 顺序 | 知识点 | 预计时间 |
|---|---|---|
| 1 | [State 与状态更新](01-state.md) | 2h |
| 2 | [Node 与 Edge](02-node-edge.md) | 2h |
| 3 | [条件路由与终止](03-conditional-routing.md) | 2h |
| 4 | [检查点与恢复](04-checkpoint.md) | 3h |
| 5 | [人工介入与审批](05-human-in-the-loop.md) | 2h |
| 6 | [状态图事件流](06-streaming.md) | 1.5h |

## 学习任务

- [ ] 按先修顺序完成知识点与边界练习。
- [ ] 运行机制示例并解释输出，不把离线替身当真实集成。
- [ ] 为本阶段交付提供可运行实现与失败测试。
- [ ] 更新状态与[学习记录](../../11-progress/README.md)。

## 阶段项目

沿用[知识库 Agent](../../09-projects/01-rag-agent/README.md)：只实现当前阶段能力；不要提前实现所有框架或多 Agent。主项目从并发执行器逐步演进为可部署应用。

## 阶段验收

可恢复图保留手写循环的行为测试，审批与副作用恢复单独验证。 真实集成缺环境时明确登记阻塞。通过示例或阅读不等于通过完整阶段验收。

## 返回

[总入口](../../README.md) · [36 周计划](../../00-roadmap/learning-schedule.md)
