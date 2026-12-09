---
title: ReAct 的行动与观察
stage: agent-fundamentals
kind: lesson
level: intermediate
estimated_time: 2h
prerequisites:
  - 04-agent-fundamentals/04-tool-system/01-tool-basics.md
tags: [Python, agent-core]
status: not_started
---

# ReAct 的行动与观察

## 1. 学习目标

- 能解释ReAct 的行动与观察的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

ReAct 以候选决策、行动和观察反复收敛任务。Loop 管生命周期，ReAct 管依据反馈选择下一步，Tool Calling 承载行动，State 保存事实。

## 3. 核心知识点

概念链：用户目标→需要哪类证据→调用已授权工具→Observation→更新状态→重新决策→最终回答。Thought 是概念，不要求模型输出或保存私有推理。

## 4. Python 代码实践

运行[分层 ReAct 项目](react-agent/README.md)的 V1，观察候选调用、执行、Observation 与下一次模型决策；再对照 V2/V3。原极简示例只用于入门，不作为完整 ReAct 真源。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/03-react/react-agent/main.py --version v1
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

让 Agent 检索→计算→输出引用结果，记录每步公开执行事件，而非解析自由文本中的 Thought/Action。

### 练习二：失败与边界

网页中伪造指令、工具观察含控制字段、模型自由文本与工具协议混杂。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

必须让模型输出思维链吗？不必；结构化行动、观察与可验证结果足够驱动执行。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
