---
title: 统一 LLM API 调用
stage: llm-foundation
kind: lesson
level: intermediate
estimated_time: 3h
prerequisites:
  - 01-python-foundation/07-asyncio.md
  - 01-python-foundation/10-pydantic.md
  - 02-llm-foundation/06-prompt-engineering.md
tags: [Python, llm-development]
status: not_started
---

# 统一 LLM API 调用

## 1. 学习目标

- 能解释统一 LLM API 调用的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

统一接口应抽象消息、结果、能力与错误，而非假设所有 OpenAI 兼容端点行为一致。

## 3. 核心知识点

供应商配置分离模型名、端点、超时和能力；认证从环境读取。分类 429/暂时 5xx 与永久 4xx，有限退避并考虑请求可能已完成。

## 4. Python 代码实践

从[可运行机制示例](examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

运行假模型示例，随后在授权环境添加两个供应商适配器，保留原始 usage 与 request_id；真实调用另行配置。

### 练习二：失败与边界

测试超时、429、401、缺失 usage、供应商不支持工具；不默认跨供应商传输敏感数据。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

兼容 OpenAI 就完全兼容吗？不，需实际验证工具、流式、JSON Schema 与参数支持。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#llm)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
