---
title: 长期记忆治理
stage: multi-agent
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 04-agent-fundamentals/07-memory/01-memory-basics.md
  - 07-multi-agent/04-hierarchical-agent.md
tags: [Python, advanced-agent]
status: not_started
---

# 长期记忆治理

## 1. 学习目标

- 能解释长期记忆治理的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

长期记忆是带来源、授权、时间和生命周期的数据；多个 Agent 共享时还需要写入冲突与撤销策略。

## 3. 核心知识点

租户/用户/作用域作为访问键；写前校验，敏感内容最小化，按期限清理；删除同步影响检索与缓存。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

为偏好/事实/任务产物分别建记录 Schema，来源不足的事实不写永久记忆。

### 练习二：失败与边界

跨角色越权、过期数据、恶意记忆注入、撤销后仍命中缓存。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

自动记住一切是否更聪明？会放大错误和隐私风险，只记明确需要且可撤销的信息。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
