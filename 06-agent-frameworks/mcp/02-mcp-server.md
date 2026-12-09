---
title: MCP Server 实现
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/mcp/01-mcp-basics.md
  - 01-python-foundation/10-pydantic.md
tags: [Python, agent-frameworks]
status: not_started
---

# MCP Server 实现

## 1. 学习目标

- 能解释MCP Server 实现的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

Server 发布受控能力，参数校验、身份绑定和实际权限检查必须在服务端执行。

## 3. 核心知识点

按官方 Python SDK 所选版本实现只读检索或计算工具；stdio 日志写 stderr，不污染协议 stdout。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

另行授权 SDK 环境后暴露 calculator，复用安全算术与输入边界；实现结构化错误而非 traceback 外泄。

### 练习二：失败与边界

非法参数、未授权资源、过大输入、工具超时与日志污染 stdout。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

只在客户端检查权限够吗？不，客户端可能被绕过，服务端必须强制校验。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#mcp)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
