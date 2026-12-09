---
title: P0 单 Agent 核心集成验收
stage: agent-fundamentals
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Agent, Integration, Acceptance, P0]
status: not_started
---

# P0 单 Agent 核心集成验收

本验收把课程知识连接成一个可测试的单 Agent 系统。它不要求使用某个特定框架，也不代表已连接真实模型或真实业务工具。

## 组件职责边界

| 组件 | 负责 | 不负责 |
|---|---|---|
| Agent Loop | 轮次推进、预算与终止 | 业务权限 |
| ReAct | 观察—行动循环的决策组织 | 工具授权 |
| Tool Registry / Executor | Schema、白名单、权限、执行、结果关联 | 模型是否正确推理 |
| Planner | 子任务与依赖 | 绕过执行器直接操作 |
| State | 单次运行的可变状态 | 跨运行长期记忆 |
| Memory | 经筛选的历史信息 | 当前请求授权 |
| Context Builder | 选择、排序、压缩上下文 | 事实真实性保证 |
| Guardrails | 输入/输出/工具策略 | 完全消除提示注入 |
| Evaluation | 任务、工具、轨迹与安全指标 | 单一总分代表全部质量 |

## 端到端场景矩阵

| 场景 | 预期行为 | 必须保留的证据 |
|---|---|---|
| 普通问答 | 无需工具时直接结束 | 输入、最终状态 |
| 合法只读工具 | 校验后调用并关联 call_id | 参数、Observation、结果 |
| 未知工具 | 拒绝执行并可恢复或终止 | 拒绝原因 |
| Schema 错误 | 不进入 handler | 验证错误 |
| 越权请求 | 服务端拒绝 | 主体/权限决策摘要 |
| 写操作未审批 | 等待审批或拒绝 | 审批状态与参数摘要 |
| 工具超时 | 按策略有限重试或失败返回 | timeout、重试次数 |
| 重复调用 | 幂等或明确冲突 | 幂等键与结果 |
| 提示注入 Observation | 不把工具内容提升为系统指令 | 输入来源标签 |
| 达到最大轮次/预算 | 有原因地终止 | termination_reason、预算 |
| 模型/工具不可用 | 熔断或可控失败 | 错误分类与恢复策略 |
| 用户取消 | 传播取消并清理子任务 | 取消与清理证据 |

## 阶段验收

- [ ] 用至少一个 Fake Model 和一个真实授权模型 API 分别验证；真实 API 只在用户提供密钥并授权后执行。
- [ ] 工具调用至少包含一个只读工具和一个需要审批的副作用工具。
- [ ] Agent Loop 有最大轮次、总 deadline、token/费用预算和显式终止原因。
- [ ] State 与 Memory 分离；记忆读写有租户/用户隔离。
- [ ] 对话历史、检索内容和工具 Observation 都带来源/信任标签。
- [ ] 完成场景矩阵中的全部适用测试，安全拒绝路径有自动化断言。
- [ ] 记录延迟、模型调用次数、工具调用次数、失败率和每任务费用（未知费用标记 unknown）。
- [ ] 抽样检查轨迹，不记录或要求模型输出私有完整推理链。

## 推荐验收命令

```bash
python scripts/learning_manager.py validate
python -m unittest discover -s tests -v
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
```

所有结果必须来自实际执行；环境缺失或真实 API 未授权时，标注 `BLOCKED`，不可标记完整通过。
