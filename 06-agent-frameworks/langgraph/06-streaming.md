---
title: 状态图事件流
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 06-agent-frameworks/langgraph/05-human-in-the-loop.md
tags: [Python, agent-frameworks]
status: not_started
---

# 状态图事件流

## 1. 学习目标

- 能解释状态图事件流的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

图状态更新、模型 Token 与自定义事件是不同流；客户端只应看到被授权的公开事件，不直接暴露完整内部 State。

## 3. 核心知识点

定义 event_id、run_id、type、payload；脱敏、顺序/重连与背压单独处理，断开是否取消任务按业务契约决定。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

映射节点开始/完成、工具结果摘要、最终回答与审批状态；文档说明继续后台运行还是取消。

### 练习二：失败与边界

慢客户端、断流重连、重复事件、敏感中间字段外泄。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

Streaming 会自动保存任务吗？不会，持久化与客户端事件传输是不同职责。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#langgraph)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
