---
title: AI 内容创作 Agent 平台：架构
stage: projects
kind: project
level: advanced
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# AI 内容创作 Agent 平台：架构

## 组件与数据流

API → Planner → Script/Storyboard → 人工确认 → AssetJob Queue → Provider adapters → ObjectStore → Reviewer → 版本绑定发布。PostgreSQL 管理业务真源，回调与副作用用幂等键。

## 核心数据

- Task：tenant_id、owner_id、task_id、state、version、deadline、budget、termination_reason。
- ToolExecution：任务与调用 ID、参数摘要、业务幂等键、状态、结果引用、审批记录。
- Artifact：来源、版本、访问范围、存储引用、创建/失效/删除时间。
- Usage：模型/供应商/request_id、输入/输出用量、是否估算、价格版本、费用与结算状态。

## 信任边界

模型只提出候选行动；执行器强制工具白名单、Schema、身份、审批与预算。检索/网页/媒体内容是不可信资料，不提升任何能力。密钥留在服务端适配器，受控桥只回传必要结果。

## 状态与恢复

pending → running → succeeded/failed/cancelled；审批态单独持久化，等待不无限占用 worker。恢复重校验权限、版本与预算。外部操作超时可能已成功，先查询状态或用稳定幂等键，不盲目重放。

## 并发与一致性

状态版本做乐观锁，费用先原子预留再结算；关键状态与幂等记录依数据库事务/唯一约束，不依赖内存。事件可采用 outbox，队列默认至少一次投递；Checkpointer 不保证外部操作 exactly-once。

## 版本与部署

实施时记录 Python、框架、数据库、供应商模型与 Schema 版本；本计划不猜测最新版本。开发替身与真实集成分开测试，配置密钥只写变量名。部署需健康检查、迁移、备份恢复与回滚方案。

[需求](requirements.md) · [验收](acceptance.md)
