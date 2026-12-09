---
title: 大模型应用开发
stage: llm-foundation
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# 大模型应用开发

## 阶段目标

第4～6周，交付：统一模型服务。流式、结构化、调用 ID、用量/重试/能力与授权真实冒烟。

## 学习顺序

- [LLM 应用基础](01-llm-basics.md)（1.5h）
- [Transformer 推理机制](02-transformer.md)（1.5h）
- [Tokenization](03-tokenization.md)（1h）
- [Token 与上下文预算](04-context-window.md)（1.5h）
- [采样参数与可重复性](05-sampling-parameters.md)（1h）
- [Prompt 与输出契约](06-prompt-engineering.md)（2h）
- [统一 LLM API 调用](07-llm-api.md)（3h）
- [流式响应与中断](08-streaming.md)（2h）
- [结构化输出与验证](09-structured-output.md)（2h）
- [Function Calling 协议](10-function-calling.md)（2h）
- [多模态输入边界](11-multimodal.md)（1.5h）
- [模型能力与 Fallback](12-model-routing.md)（1h）


## 学习任务

- [ ] 先修能力与本节练习有证据。
- [ ] 正常、边界、故障和权限负例分别验证。
- [ ] 记录版本与真实环境；不默认安装依赖。

## 阶段项目

沿用一个知识库/研究Agent，从模型服务逐步扩展到长期任务与部署。外部浏览器/编码/模型/数据库实验先具备授权环境，不把离线假模型作为真实集成。

## 阶段验收

流式、结构化、调用 ID、用量/重试/能力与授权真实冒烟。能独立运行当前切片，报告失败与未覆盖条件。

[36周计划](../00-roadmap/learning-schedule.md) · [总入口](../README.md)
