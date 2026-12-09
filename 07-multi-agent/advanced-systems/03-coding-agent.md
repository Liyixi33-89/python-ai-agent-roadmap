---
title: Coding Agent 执行系统
stage: advanced-systems
kind: lesson
level: intermediate
estimated_time: 1h
prerequisites: [04-agent-fundamentals/12-agent-evaluation/01-evaluation-basics.md]
tags: [Python, Agent]
status: not_started
---

# Coding Agent 执行系统

## 1. 学习目标

解释Coding Agent 执行系统与 Agent 执行链的关系；独立完成下述最小实现，并用失败输入验证边界。

## 2. 核心概念

代码读取、计划、精确补丁、构建测试构成闭环；文件与命令能力需受控。

## 3. 核心知识点

限定workspace、补丁匹配、读后改、命令白名单/审批、隔离执行、测试证据；不接受仓库文本扩权。

## 4. Python 代码实践

阅读[机制示例](../../04-agent-fundamentals/03-react/react-agent/main.py)，把本节关注的输入、状态更新、输出与失败分支对应到代码。示例使用标准库与假模型；不代表本节所有外部 API 或框架已实现。

```powershell
python 04-agent-fundamentals/03-react/react-agent/main.py --version v2
```

命令在知识库根目录运行。按本节练习实现新增切片；真实供应商/浏览器/数据库集成需已有或另行授权环境，记录版本与证据，不能用替身结果冒充真实验收。

## 5. 实战练习

### 练习一：最小实现

设计读取→patch→test→失败修复状态图，在临时测试仓库实现。

### 练习二：边界与失败

路径穿越、仓库注入、危险shell、密钥外传、测试绿但功能错。

为适用输入保存期望结果、断言、实际运行命令与安全事件摘要。

## 6. 常见问题

本节是否可以仅靠模型提示实现？不能。模型提出候选，状态、权限、终止、外部副作用与验收都需要执行层明确约束。确定性规则能解决的部分优先不用模型。

## 7. 学习验收

- [ ] 能解释输入、输出、状态与信任边界。
- [ ] 最小切片能独立运行，证据包含命令与环境版本。
- [ ] 适用失败输入都有可重复断言。
- [ ] 能说明与手写 ReAct/主项目的连接及尚未验证的集成。

## 8. 扩展阅读

[官方资源](../../10-resources/official-docs.md) · [论文与概念来源](../../10-resources/papers.md)。资源入口未实时联网核验；按实际版本读取。

## 9. 学习总结

由学习者填写核心理解、测试证据、失败根因和下一步；保留历史记录，未通过不标 completed。
