---
title: 人工介入与审批
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/langgraph/04-checkpoint.md
tags: [Python, agent-frameworks]
status: not_started
---

# 人工介入与审批

## 1. 学习目标

- 能解释人工介入与审批的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

中断把待审批动作持久化，由授权的人恢复执行。审批不是一句自然语言同意，而是绑定动作的可审计授权。

## 3. 核心知识点

审批记录绑定身份、参数摘要、版本、有效期与单次消费；恢复前重校验，批准后参数改变必须重新申请。

## 4. Python 代码实践

从[可运行机制示例](../../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

实现只读查询后申请写操作审批，支持 approve/reject/expired，并审计恢复者。

### 练习二：失败与边界

重复批准、过期、错误用户、批准后参数变更、恢复节点重复执行。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

interrupt 前的代码会重跑吗？具体行为依框架版本，按可重放设计并实际测恢复。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#langgraph)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
