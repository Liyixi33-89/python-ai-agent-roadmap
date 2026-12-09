---
title: 数据分析 Agent 验收
stage: projects
kind: project
level: advanced
estimated_time: 0h
prerequisites: []
tags: [Python, Data]
status: not_started
---

# 数据分析 Agent 验收

- [ ] A1→R1：合法CSV可追踪来源/版本；超大、坏编码、错类型、任意路径拒绝。
- [ ] A2→R2：分组求和/均值与固定答案一致；未知字段、任意代码/SQL和写入拒绝。
- [ ] A3→R3：数字与观察对应、引用dataset/version真实；无数据返回unknown，不捏造结论。
- [ ] A4→R4：跨租户访问拒绝；取消/恢复不重置轮数/时限/费用；pending与工具结果正确配对。
- [ ] A5→R5：真实授权模型/数据库一条端到端通过；固定集报告成功率、费用和P95，部署/回滚说明齐全。
- [ ] 日志不含密钥或多余原始数据，数据传输与保留删除范围明确。

## 证据

| 验收 | 环境与版本 | 输入/命令 | 结果与证据 | 未覆盖边界 |
|---|---|---|---|---|

不预填通过；替身与真实环境单列，未满足项记入知识缺口。商业上线需另做容量/安全/运维审核。

[需求](requirements.md) · [架构](architecture.md) · [项目日志](../../11-progress/project-progress.md)
