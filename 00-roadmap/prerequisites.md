---
title: 先修与学习依赖
stage: roadmap
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# 先修与学习依赖

## 主线

1. [Python 类型](../01-python-foundation/06-type-hints.md)与[异步](../01-python-foundation/07-asyncio.md)。
2. [LLM API](../02-llm-foundation/07-llm-api.md)与[Function Calling](../02-llm-foundation/10-function-calling.md)。
3. [Agent Loop](../04-agent-fundamentals/02-agent-loop/01-agent-loop-basics.md)→[工具系统](../04-agent-fundamentals/04-tool-system/README.md)。
4. [ReAct](../04-agent-fundamentals/03-react/README.md)→[状态/检查点](../04-agent-fundamentals/06-state-management/README.md)。
5. [规划](../04-agent-fundamentals/05-planning/README.md)、[记忆](../04-agent-fundamentals/07-memory/README.md)、[上下文](../04-agent-fundamentals/09-context-engineering/README.md)。
6. [安全](../04-agent-fundamentals/11-guardrails/README.md)与[评估](../04-agent-fundamentals/12-agent-evaluation/README.md)。
7. [模式选型](../05-agent-design-patterns/README.md)→[框架](../06-agent-frameworks/README.md)→[高级系统](../07-multi-agent/README.md)→[工程](../08-agent-engineering/README.md)。

## 依赖口径

Frontmatter 的 prerequisites 是最小真实能力依赖，不是所有推荐阅读。文档之间引用不自动构成先修。设计模式页是 guide，仅链接唯一原理真源，不重复计完成率。

已有能力可凭验收证据标完成，新扩展课程不会自动继承父课程完成。状态/Loop/Tool互相运行协作，不应在先修图造循环；先学基本契约，再在ReAct项目串联。

## 检查

```powershell
python scripts/learning_manager.py validate
python scripts/learning_manager.py next --limit 5
```

拒绝不存在先修、依赖循环和未满足先修的 completed。进度不等于能力，实际证据按技能矩阵记录。
