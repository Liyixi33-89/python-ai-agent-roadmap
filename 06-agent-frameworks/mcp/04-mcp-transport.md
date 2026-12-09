---
title: stdio 与 Streamable HTTP
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/mcp/03-mcp-client.md
tags: [Python, agent-frameworks]
status: not_started
---

# stdio 与 Streamable HTTP

## 1. 学习目标

- 能解释stdio 与 Streamable HTTP的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

stdio 常用于本地进程通信；Streamable HTTP 用 HTTP 承载协议与会话，认证和部署边界不同。

## 3. 核心知识点

按当前 SDK/协议文档核验会话、HTTP 与安全要求；本地服务不等于可信，HTTP 需 TLS、Origin 校验、身份与最小权限。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

对同一只读工具设计两种启动方式，记录版本与访问控制；不要把旧 HTTP+SSE 教程接口混用。

### 练习二：失败与边界

未认证访问、错误 Origin、断流、会话跨用户、反向代理超时。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

会话 ID 可以当凭据吗？不能，认证授权仍须独立实现并在每次访问检查。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#mcp)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
