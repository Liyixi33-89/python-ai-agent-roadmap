---
title: 课程优先级与选修边界
stage: roadmap
kind: guide
level: beginner
estimated_time: 0h
prerequisites: []
tags: [Roadmap, Priority]
status: not_started
---

# 课程优先级与选修边界

本文件定义主线的必学范围与选修边界。优先级描述学习路线，不替代课程 frontmatter 的 `status`，也不改变课程完成率统计。

## 优先级定义

| 级别 | 含义 | 完成要求 |
|---|---|---|
| P0 必学 | AI Agent Python 工程师的核心能力，主线不可跳过 | 课程练习、测试和阶段交付均通过 |
| P1 方向选学 | 对特定岗位/产品有价值，但不阻塞主线 | 按项目需求选择至少一个代表性实践 |
| P2 拓展了解 | 前沿或成本较高的专题 | 能说明概念、风险和适用场景即可 |

## 模块优先级

| 模块 | 优先级 | 学习边界与要求 |
|---|---|---|
| 00-roadmap | P0 | 路线、先修、技能矩阵、验收标准 |
| 01-python-foundation | P0 | 全部必学；异步、类型、测试是 Agent 工程基础 |
| 02-llm-foundation | P0 | 全部必学；至少完成一个真实授权模型 API 冒烟 |
| 03-rag | P0 | 核心检索、引用、权限、评估必学；具体向量数据库产品可选 |
| 04-agent-fundamentals | P0 | 全部核心机制必学；手写 Agent 必须完成 |
| 05-agent-design-patterns | P0 | 学会比较和选型；不重复实现已在 fundamentals 学过的机制 |
| 06-agent-frameworks | P0（框架基础）/ P1（框架广度） | 至少深入一个框架；其余框架做对比阅读；MCP 基础必学 |
| 07-multi-agent | P1 | 先完成单 Agent 基线；至少实践一种协作拓扑；高级自动化按目标选一条 |
| 08-agent-engineering | P0 | 服务化、持久化、队列、可观测性、安全、测试与部署必学 |
| 09-projects | P0 | 四个项目中只选一个作为主项目完整交付 |
| 10-resources | P2 | 按主题查阅，不作为课程完成率门槛 |
| 11-progress | P0 | 持续记录学习证据、项目进展和知识缺口 |

## 高级专题选择规则

| 专题 | 建议级别 | 何时深入 |
|---|---|---|
| LangGraph | P0 | 需要有状态工作流、检查点和人工审批时 |
| PydanticAI | P1 | 需要类型安全、依赖注入和轻量 Agent 时 |
| LlamaIndex | P1 | RAG/数据连接是主要产品能力时 |
| MCP | P0 基础 / P1 深入 | 需要跨客户端暴露工具或接入外部工具生态时 |
| Multi-Agent | P1 | 单 Agent 在职责隔离、并行或独立上下文上确有瓶颈时 |
| Browser Agent | P1 | 项目明确需要网页自动化且有授权测试环境时 |
| Coding Agent | P1 | 需要受控代码读写、命令执行与测试闭环时 |
| Computer Use | P2 | 有真实桌面自动化需求和隔离环境时 |
| Multimodal Agent | P1 | 产品需要图像、音频或视频理解/生成时 |
| Long-running Agent | P1 | 任务跨进程/跨天，要求持久化、续跑和人工接管时 |
| Sandbox | P0 安全概念 / P1 深入实现 | Agent 可执行不可信代码或高风险工具时 |

## 允许跳过的条件

已掌握课程可以申请免修，但至少提交以下一种证据：

- 独立完成的同等功能代码及测试。
- 已上线或可复现项目中的对应实现与验收记录。
- 限时实操通过，并能解释异常路径、设计取舍和安全边界。

免修只代表该课程不再重复学习，不代表相关技能自动达到 L2/L3。请在 `11-progress/project-progress.md` 或周报中记录证据与决定。

## 逐课质量审计

- [P0/P1 逐课审计台账](p0-p1-course-audit.md)：列出全部课程、优先级和逐项审计状态。
- [P0 单 Agent 集成验收](../04-agent-fundamentals/p0-core-integration-acceptance.md)：主线阶段出口标准。
- [P0 安全 Tool Calling 实战](../04-agent-fundamentals/04-tool-system/tool-calling-p0-lab.md)：工具执行安全验收。
- [P0 异步任务执行器实战](../01-python-foundation/async-task-executor-p0.md)：异步工程能力验收。

## 本轮逐课清单统计

当前知识库包含 152 门 `kind: lesson` 课程，初步分级为 **P0 124 门、P1 28 门**。该数字是路线优先级分类，不代表逐课内容审计已经通过。逐课审计状态以 [P0/P1 课程审计台账](p0-p1-course-audit.md) 为准；未提供证据的课程保持待审计。
