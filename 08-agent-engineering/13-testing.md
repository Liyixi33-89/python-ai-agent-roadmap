---
title: 分层测试与故障注入
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 08-agent-engineering/01-fastapi.md
  - 08-agent-engineering/04-message-queue.md
tags: [Python, engineering]
status: not_started
---

# 分层测试与故障注入

## 1. 学习目标

- 能解释分层测试与故障注入的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

单元测试验证纯逻辑，集成测试验证真实边界，端到端验证业务。假模型提高稳定性但不证明供应商兼容。

## 3. 核心知识点

课程早期用 unittest 无依赖测试，工程项目用已有/授权 pytest；固定 fixture、版本与随机性，隔离离线和付费测试。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

设计矩阵涵盖路由、工具、检索 ACL、恢复、审批与真实模型冒烟；运行本仓库标准库测试。

### 练习二：失败与边界

请求超时但写入成功、断流、重复执行、跨租户、缺用量与预算耗尽。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

单测全绿等于生产可用吗？不，环境、接口、负载和权限还需真实测试。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
