---
title: 生产级工程化
stage: agent-engineering
kind: index
level: advanced
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# 生产级工程化

## 阶段目标

第27～29周，交付：可部署服务。身份/租户、队列、持久幂等、Trace、取消/恢复、安全与运维。

## 学习顺序

- [FastAPI 服务接口](01-fastapi.md)（2h）
- [PostgreSQL 任务与业务数据](02-postgresql.md)（2h）
- [Redis 缓存与限额](03-redis.md)（1.5h）
- [任务队列与重投](04-message-queue.md)（2h）
- [后台任务生命周期](05-background-tasks.md)（1h）
- [Docker 运行隔离](06-docker.md)（1.5h）
- [日志与可观测性](07-observability.md)（1.5h）
- [Trace 与 Span](08-tracing.md)（1h）
- [重试与截止时间](09-retry-timeout.md)（1h）
- [幂等与一致性](10-idempotency.md)（1h）
- [服务安全与商业边界](11-security.md)（2h）
- [部署与上线验收](12-deployment.md)（2h）
- [分层测试与故障注入](13-testing.md)（2h）


## 学习任务

- [ ] 先修能力与本节练习有证据。
- [ ] 正常、边界、故障和权限负例分别验证。
- [ ] 记录版本与真实环境；不默认安装依赖。

## 阶段项目

沿用一个知识库/研究Agent，从模型服务逐步扩展到长期任务与部署。外部浏览器/编码/模型/数据库实验先具备授权环境，不把离线假模型作为真实集成。

## 阶段验收

身份/租户、队列、持久幂等、Trace、取消/恢复、安全与运维。能独立运行当前切片，报告失败与未覆盖条件。

[36周计划](../00-roadmap/learning-schedule.md) · [总入口](../README.md)
