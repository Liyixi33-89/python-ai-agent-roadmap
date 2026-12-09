---
title: MCP 能力与边界
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 04-agent-fundamentals/04-tool-system/01-tool-basics.md
tags: [Python, agent-frameworks]
status: not_started
---

# MCP 能力与边界

## 1. 学习目标

- 能解释MCP 能力与边界的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

MCP 规范客户端与服务端之间的工具、资源和提示交换；它不是 Agent Loop，也不自动让工具安全。

## 3. 核心知识点

区分 Tools 可执行能力、Resources 可读数据与 Prompts 模板；进行能力协商。服务端返回内容均按不可信数据处理。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

将已有工具契约映射为 MCP Tool，列出资源 URI 与提示模板用途；记录最小能力集。

### 练习二：失败与边界

未知能力、Schema 漂移、服务端恶意提示、过大资源。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

MCP 是否替代 REST？不，它标准化面向模型的发现与调用，业务服务仍可用 REST。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#mcp)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
