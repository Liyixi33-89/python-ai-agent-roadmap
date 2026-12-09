---
title: 学习管理器与离线示例使用指南
stage: roadmap
kind: guide
level: beginner
estimated_time: 0h
prerequisites: []
tags: [Python, CLI]
status: not_started
---

# 学习管理器与离线示例使用指南

## 环境与运行

Python 3.12+，标准库即可，无需安装依赖和模型密钥。以下命令在 `python-ai-agent-roadmap/` 根目录执行；管理器按自身位置定位知识库，不依赖当前工作目录。

```powershell
python scripts/learning_manager.py validate
python scripts/learning_manager.py progress
python scripts/learning_manager.py next --limit 5
python -m unittest discover -s tests -v
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
```

管理器只读 Markdown，不替学习者修改完成状态；返回码 0 表示通过，1 表示存在文档错误。Python 测试可能产生 `__pycache__`，临时测试文件会自动回收。

## 元数据与统计

所有 Markdown 使用 [文档规范](../CONTRIBUTING.md) 的 YAML 子集。`kind: lesson` 才计入课程完成率，预计小时数不等于完整项目工时。先修必须使用根目录相对 `.md` 路径；未满足先修、completed 和 blocked 课程不会作为新任务推荐，已满足先修的 in_progress 优先。

`next` 输出适合开始的知识点，不分配固定日期或替你决定每日空闲时间。周次与真实进度仍由 [36 周计划](../00-roadmap/learning-schedule.md) 和 [周报](../11-progress/weekly-report.md) 管理。

## 校验范围

- 必填字段、枚举、预计时间格式、tags/prerequisites 列表。
- 本地内联 Markdown 链接与课程使用的简单标题锚点； fenced code 中的示例链接忽略。
- 依赖存在性、循环，以及完成课程的先修状态。
- 知识点九节结构；独立 Python 文件的语法解析。

不是完整 YAML/Markdown 解析器，不支持任意 YAML 对象、复杂转义、引用式链接与所有 Markdown 锚点方言。外部 URL 不联网检测；不验证课程代码的真实模型兼容、语义正确性、数据库部署或生产安全。

## 分层 ReAct 项目

新增 [V1/V2/V3 项目](../04-agent-fundamentals/03-react/react-agent/README.md)：单工具→多工具→错误恢复/SQLite续跑，三版共享内核。根目录测试通过独立子进程运行项目回归，避免通用模块名污染。旧极简 Agent 保留为入门示例，不能替代分层实现。

## 示例与预期结果

| 示例 | 命令 | 预期结果 | 未实现边界 |
|---|---|---|---|
| [并发任务](../01-python-foundation/examples/async_tasks.py) | `python 01-python-foundation/examples/async_tasks.py` | 两个成功、一个超时，峰值并发 2 | 真实 HTTP、持久任务、Pydantic |
| [模型接口](../02-llm-foundation/examples/model_client.py) | `python 02-llm-foundation/examples/model_client.py` | 暂时故障重试后 fake 输出，usage 为 null | 真实供应商、SSE、Schema 模式 |
| [词法检索](../03-rag/examples/lexical_retrieval.py) | `python 03-rag/examples/lexical_retrieval.py` | 仅 team-a 可访问来源 guide | Embedding、BM25、向量库、真实生成 |
| [手写 Agent](../04-agent-fundamentals/examples/basic_agent.py) | `python 04-agent-fundamentals/examples/basic_agent.py` | 两轮、两工具，计算值 20 与来源，状态 completed | 持久副作用、审批、文件/SQL/网络工具、框架 |

Agent 的 `fixture_tokens` 是假模型测试计数，不是实际用量或费用。它在每次假模型返回后检查，不能保证真实供应商花费不超预留；生产需调用前预留预算、限制输出、调用后结算，未知用量采用保守策略。取消向调用方传播，协程超时不等于可终止任意阻塞代码。

## 维护与扩展

新增课程保留统一结构与有效先修；测试不把全库状态固定为未开始，所以可以正常更新学习进度。框架、HTTP、PDF/Word、数据库与付费 API 示例是后续课程实现任务，在已有或另行授权的环境完成，不自动安装依赖。

[总入口](../README.md)
