---
title: State 与状态更新
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 04-agent-fundamentals/02-agent-loop/03-loop-control.md
tags: [Python, agent-frameworks]
status: not_started
---

# State 与状态更新

## 1. 学习目标

- 能解释State 与状态更新的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

State 是节点之间共享的类型化数据；reducer 决定并发更新如何合并，不是所有字段都直接覆盖。

## 3. 核心知识点

区分任务状态、消息和运行配置；并行分支使用独立键或显式 reducer，外部身份不能从模型状态取值。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计消息、资料、预算和终止原因的 State；将手写示例事件映射成状态变更表。

### 练习二：失败与边界

两分支同时写同键、旧消息重复追加、用户伪造身份状态。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

State 放得越多越好吗？只放恢复所需数据，敏感资料与大文件保留受控引用。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#langgraph)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
