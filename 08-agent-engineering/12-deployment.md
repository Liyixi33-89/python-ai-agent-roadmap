---
title: 部署与上线验收
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 08-agent-engineering/11-security.md
  - 08-agent-engineering/06-docker.md
tags: [Python, engineering]
status: not_started
---

# 部署与上线验收

## 1. 学习目标

- 能解释部署与上线验收的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

部署包括版本、配置、数据库迁移、健康检查、回滚、告警与恢复，不只是服务能启动。

## 3. 核心知识点

区分 liveness/readiness；新任务与恢复任务版本兼容；设费用熔断和人工接管。备份必须演练恢复。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

整理部署清单、环境变量名、迁移顺序、回滚和故障操作手册；记录单用户 MVP 与商业上线差距。

### 练习二：失败与边界

供应商宕机、数据库不可用、版本升级恢复失败、备份无法还原、配额耗尽。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

服务返回 200 就算健康吗？需区分进程存活与依赖就绪，避免把外部模型失败触发重启风暴。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
