---
title: P0 P1 优化变更记录
stage: roadmap
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Changelog, Quality]
status: not_started
---

# P0 / P1 优化变更记录

## 本轮新增

- `00-roadmap/p0-p1-course-audit.md`：152 门课程逐课审计台账，初步分级 P0 124 / P1 28；全部保持待审计，避免伪造通过状态。
- `00-roadmap/p1-specialization-guide.md`：P1 专题的选型条件、最小实践产出和完成证据。
- `01-python-foundation/async-task-executor-p0.md`：有界异步执行器实战，覆盖并发、超时、结构化取消和失败边界。
- `04-agent-fundamentals/04-tool-system/tool-calling-p0-lab.md`：安全 Tool Calling 实战，覆盖服务端身份、租户隔离、审批、幂等和审计。
- `04-agent-fundamentals/p0-core-integration-acceptance.md`：单 Agent 核心集成场景与阶段验收矩阵。

## 本轮修改

- 更新 `AGENTS.md`：增加逐课审计状态、版本核验、mock 与真实集成边界要求。
- 更新课程优先级与相关模块入口，连接 P0 实战和 P1 选修指南。
- 更新 asyncio 与 Tool Calling 基础课的进阶实战链接。

## 验收边界

- `learning_manager.py validate`：通过（240 篇 Markdown、152 门课程；元数据、本地链接、先修、结构和 Python 语法）。
- 根目录 unittest：46/46 通过。
- ReAct 项目 unittest：15/15 通过。
- 新增 asyncio Lab：抽取文档代码并实际运行，退出码 0。
- 未验证外部 URL、真实模型 API、真实向量数据库、MCP 服务和第三方框架在线集成。
- 逐课审计台账仍为待审计；本轮完成了分类、标准和关键 P0 实战补强，不将其包装成 152 门逐课内容均已审查通过。
