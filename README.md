---
title: Python AI Agent 工程师系统学习知识库
stage: roadmap
kind: index
level: beginner
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# Python AI Agent 工程师系统学习知识库

一套以独立设计、实现、评估和部署Agent应用为目标的可执行Markdown知识库，不是LangChain教程目录。

## 五层知识体系

| 知识层 | 内容 | 核心交付 |
|---|---|---|
| L1 基础 | Python/LLM/RAG | 模型服务与知识系统 |
| L2 核心 | Loop/ReAct/Tool/State/Planning/Memory/Context | 手写可恢复Agent |
| L3 架构 | 设计模式/框架/MCP | 受控有状态工作流 |
| L4 高级 | 多角色、Browser/Coding/媒体/长任务 | 授权自动化切片 |
| L5 工程 | 服务/队列/持久化/Trace/安全/评估 | 可部署产品与运维证据 |

能力矩阵L1～L3表示熟练度，不等同这里的知识层级。

## 周期与导航

36周主线，每周10～15h；已有经验者凭验收压缩到30周。一个主项目持续演进；高级方向和其他产品按需选修，不承诺同时完成全部生产系统。

| 周次 | 主题 | 入口 |
|---|---|---|
| 1～3 | Python 工程基础 | [进入](01-python-foundation/README.md) |
| 4～6 | LLM 基础与应用 | [进入](02-llm-foundation/README.md) |
| 7～9 | RAG 知识系统 | [进入](03-rag/README.md) |
| 10～15 | Agent 核心原理 | [进入](04-agent-fundamentals/README.md) |
| 16～18 | 设计模式 | [进入](05-agent-design-patterns/README.md) |
| 19～22 | 框架与 MCP | [进入](06-agent-frameworks/README.md) |
| 23～26 | 多 Agent 与高级自动化 | [进入](07-multi-agent/README.md) |
| 27～29 | 生产工程 | [进入](08-agent-engineering/README.md) |
| 30～36 | 综合项目 | [进入](09-projects/README.md) |
| 按需 | 资源与论文 | [进入](10-resources/README.md) |
| 每周 | 学习记录 | [进入](11-progress/README.md) |

## 路线与规范

- [完整路线](00-roadmap/learning-roadmap.md)、[36周计划](00-roadmap/learning-schedule.md)、[先修](00-roadmap/prerequisites.md)。
- [技能矩阵](00-roadmap/skill-matrix.md)、[必学/选学优先级](00-roadmap/course-priority.md)、[验收清单](00-roadmap/learning-checklist.md)、[目录迁移记录](00-roadmap/migration-v2.md)。
- [编写规范](CONTRIBUTING.md)、[Coding Agent执行规则](AGENTS.md)、[知识点模板](templates/knowledge-point.md)、[学习任务模板](templates/learning-task.md)、[阶段验收模板](templates/acceptance-report.md)。

## 推荐执行方式

1. 先看 [必学/选学优先级](00-roadmap/course-priority.md)，确定当前主线范围。
2. 通过 `python scripts/learning_manager.py next --limit 5` 获取满足先修的候选课程。
3. 每次只完成一个知识点或一个明确的小任务，按 [学习任务模板](templates/learning-task.md) 留下证据。
4. 通过代码、测试和解释验收后，再由学习者确认是否更新课程状态。
5. 阶段结束使用 [阶段验收模板](templates/acceptance-report.md) 记录结果。

不要把课程阅读完成率等同于工程能力；必学课程、项目交付、真实集成和生产就绪是不同验收层级。

## ReAct主线

[11篇机制文档](04-agent-fundamentals/03-react/README.md)→[V1/V2/V3分层项目](04-agent-fundamentals/03-react/react-agent/README.md)。模型提出候选行动，执行器校验与执行，Observation回传后更新State再判断；Thought是概念，不要求保存完整私有推理。

## 开始使用

Python3.12+，标准库示例无需安装依赖或密钥。命令在知识库根目录执行：

```powershell
python scripts/learning_manager.py validate
python scripts/learning_manager.py progress
python scripts/learning_manager.py next --limit 5
python -m unittest discover -s tests -v
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
python 04-agent-fundamentals/03-react/react-agent/main.py --version v2
```

[辅助工具指南](scripts/README.md)描述校验范围与示例边界。只统计lesson，模式索引不重复计进度；状态由学习者按证据更新，已有日志与状态未清空。

## 完成口径

资料已编写、离线机制已测、真实集成已验收、商业上线是不同结果。外部URL未实时联网核验，框架/数据库/浏览器/付费模型不自动安装或调用。上线另需认证、租户隔离、配额、数据保留/删除、密钥与工具隔离、备份恢复和真实质量/成本证据。
