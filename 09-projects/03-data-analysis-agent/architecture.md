---
title: 数据分析 Agent 架构
stage: projects
kind: project
level: advanced
estimated_time: 0h
prerequisites: []
tags: [Python, Data]
status: not_started
---

# 数据分析 Agent 架构

API认证→任务服务→ReAct→Schema与权限校验→确定性分析工具→结构化数值观察→模型解释→结果核验。CSV/数据库真源与模型上下文分离；仅聚合结果和必要字段摘要进入模型。

## 数据与状态

Dataset包含tenant、owner、版本、来源、列类型与存储引用。AnalysisRequest仅接受预注册字段/聚合/过滤枚举；字段表达式不执行代码。Task包含phase、pending、轮次、预算、截止时间、终止原因与结果引用。工具结果带dataset/version/fields/values，回答引用必须真实存在。

## 可靠性

只读查询也限时/限行数/并发；SQL参数化且表名/字段来自服务端白名单。恢复重校验当前权限与数据版本；队列至少一次重投按task/call/参数去重，缓存key含租户和版本。生产checkpoint按用户/租户授权，普通SQLite示例不代表多worker安全。

## 测试与部署

纯聚合用标准答案，模型解释独立测引用和数字。固定集版本，真实LLM/数据库与离线替身分开；部署包含配置、迁移、健康检查、取消/恢复与费用熔断。

[需求](requirements.md) · [验收](acceptance.md)
