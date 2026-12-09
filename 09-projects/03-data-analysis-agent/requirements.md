---
title: 数据分析 Agent 需求
stage: projects
kind: project
level: advanced
estimated_time: 0h
prerequisites: []
tags: [Python, Data]
status: not_started
---

# 数据分析 Agent 需求

| 编号 | 能力 | 要求 |
|---|---|---|
| R1 | 数据导入 | 授权CSV，大小/编码/字段类型/空值校验，tenant/来源/hash/version；不读取任意文件 |
| R2 | 受控分析工具 | 预注册筛选/分组/求和/均值，不让模型执行任意SQL/Python；数据库只读角色 |
| R3 | ReAct与解释 | 模型根据观察选择工具，输出数字必须对应计算结果，引用数据集与字段 |
| R4 | 长任务与成本 | 有ID、限轮/时限/预算、取消/暂停恢复；身份绑定与公开轨迹 |
| R5 | 评估与部署 | 固定标准答案，正常/非法字段/越权/缺数据/恢复，报告费用延迟与运行方式 |

## 非功能与非目标

禁止跨租户、任意代码和写数据库；大数据/图表/预测模型为后续扩展。真实数据向外部模型传输需授权，提示只给必要聚合；上线另需数据保留删除、容量与安全审核。

[架构](architecture.md) · [验收](acceptance.md)
