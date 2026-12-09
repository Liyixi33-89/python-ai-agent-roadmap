---
title: Agent 框架与 MCP
stage: agent-frameworks
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# Agent 框架与 MCP

## 目标

第19～22周，将已验收的手写机制映射到框架，不把框架当权限/幂等实现。

## 顺序

- 19～20周：[LangGraph](langgraph/README.md)，State/路由/检查点/人工介入/流式。
- 21周：[PydanticAI](pydantic-ai/README.md)一个强类型切片；[LlamaIndex](llamaindex/README.md)RAG选修。
- 22周：[MCP](mcp/README.md)只读Server/Client与传输授权。

## 阶段项目与验收

迁移同一主项目与同集测试；真实重启恢复、租户隔离、幂等副作用、审批动作版本与断连错误通过。假模型/内存检查点与生产数据库证据分开。

[总入口](../README.md)
