---
title: GitHub 源码学习索引
stage: resources
kind: resource
level: beginner
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# GitHub 源码学习索引

## 推荐阅读对象

| 项目 | 仓库 | 阅读任务 |
|---|---|---|
| OpenAI Python SDK | [源码](https://github.com/openai/openai-python) | 找超时、重试、流式与异常实现 |
| LangGraph | [源码](https://github.com/langchain-ai/langgraph) | 看 checkpoint 与中断测试，验证副作用重放 |
| PydanticAI | [源码](https://github.com/pydantic/pydantic-ai) | 看类型契约、工具与测试替身 |
| MCP Python SDK | [源码](https://github.com/modelcontextprotocol/python-sdk) | 看 Server/Client 生命周期与传输样例 |
| Qdrant Client | [源码](https://github.com/qdrant/qdrant-client) | 看 upsert、过滤、删除与错误处理 |

## 阅读规范

未实时核验版本。不要直接运行陌生仓库安装脚本；先检查依赖、启动命令、网络访问与许可证。固定 commit/tag，再记录你复现的环境。源码例子只作机制参照，不能取代项目权限和故障验收。

## 源码笔记

每次记录：仓库 URL、tag/commit、访问日期、关键文件、读到的机制、复现实验与未解决问题。将证据写入学习周报。
