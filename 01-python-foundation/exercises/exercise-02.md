---
title: 练习：可替换模型调用器
stage: python-foundation
kind: exercise
level: beginner
estimated_time: 3h
prerequisites:
  - 01-python-foundation/10-pydantic.md
  - 01-python-foundation/07-asyncio.md
tags: [Python]
status: not_started
---

# 练习：可替换模型调用器

## 输入与范围

输入消息与模型配置，输出 content、usage、request_id 与错误类型。先使用本地假模型，不需要密钥。真实 HTTP 适配是第二阶段任务。

## 要求

定义 Protocol 并注入 FakeClient；限制并发与超时；usage 缺失保持未知，重试仅针对声明可重试的暂时故障。日志只记录安全元数据。

## 验收

- [ ] 同一调用器可换两个假客户端，不改变使用方契约。
- [ ] 空消息、非法参数、超时与暂时故障分别覆盖。
- [ ] 不吞取消，不重试永久错误，重试次数有限。
- [ ] 说明静态类型与 Pydantic 运行校验的区别。

[模型示例](../../02-llm-foundation/examples/model_client.py) · [阶段](../README.md)
