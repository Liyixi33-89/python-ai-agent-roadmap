---
title: MCP 工具连接协议
stage: agent-frameworks
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# MCP 工具连接协议

## 阶段目标

只读 Server/Client 完成发现与调用，覆盖认证、断连和错误参数。

## 时间与先修

第 22 周。各知识点元数据列出真实先修，脚本可检查依赖。下表工时仅为起步学习与局部练习，完整项目与复盘按总体每周 10～15h 安排。

## 学习顺序

| 顺序 | 知识点 | 预计时间 |
|---|---|---|
| 1 | [MCP 能力与边界](01-mcp-basics.md) | 1.5h |
| 2 | [MCP Server 实现](02-mcp-server.md) | 2h |
| 3 | [MCP Client 生命周期](03-mcp-client.md) | 2h |
| 4 | [stdio 与 Streamable HTTP](04-mcp-transport.md) | 2h |

## 学习任务

- [ ] 按先修顺序完成知识点与边界练习。
- [ ] 运行机制示例并解释输出，不把离线替身当真实集成。
- [ ] 为本阶段交付提供可运行实现与失败测试。
- [ ] 更新状态与[学习记录](../../11-progress/README.md)。

## 阶段项目

沿用[知识库 Agent](../../09-projects/01-rag-agent/README.md)：只实现当前阶段能力；不要提前实现所有框架或多 Agent。主项目从并发执行器逐步演进为可部署应用。

## 阶段验收

只读 Server/Client 完成发现与调用，覆盖认证、断连和错误参数。 真实集成缺环境时明确登记阻塞。通过示例或阅读不等于通过完整阶段验收。

## 返回

[总入口](../../README.md) · [36 周计划](../../00-roadmap/learning-schedule.md)
