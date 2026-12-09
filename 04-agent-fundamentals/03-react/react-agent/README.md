---
title: 手写 ReAct V1～V3 项目
stage: agent-fundamentals
kind: project
level: intermediate
estimated_time: 0h
prerequisites: [04-agent-fundamentals/03-react/01-react-basics.md]
tags: [Python, ReAct]
status: not_started
---

# 手写 ReAct V1～V3 项目

## 范围与版本

Python 3.12+，仅标准库。V1 单计算工具，V2 检索+计算，V3 增加只读暂时错误的有限重试、SQLite 状态与暂停/恢复。三版共享同一内核，不维护三份循环。模型、资料和用量都是 fixture，没有网络请求或真实天气。

## 组件职责

| 文件 | 职责 |
|---|---|
| `main.py` | 命令行与显式检查点路径 |
| `agent.py` | 注入模型、注册表、存储与身份范围 |
| `llm.py` | ToolCall/Decision 与假模型 |
| `state.py` | 状态、事件、版本与 SQLite 存储 |
| `tools/registry.py` | 名称白名单、Schema、严格参数 |
| `tools/search.py` | 内置资料，只读且标记来源 |
| `tools/calculator.py` | AST 白名单算术，禁止 eval/函数/幂 |
| `execution/loop.py` | 决策、pending、观察、状态与终止 |
| `execution/executor.py` | 超时、有限重试与错误映射 |
| `execution/observation.py` | 规范观察与输出大小 |

## 运行

在知识库根目录执行：

```powershell
python 04-agent-fundamentals/03-react/react-agent/main.py --version v1
python 04-agent-fundamentals/03-react/react-agent/main.py --version v2
python 04-agent-fundamentals/03-react/react-agent/main.py --version v3 --db 04-agent-fundamentals/03-react/react-agent/demo.sqlite --run-id lesson-1 --step-limit 1
python 04-agent-fundamentals/03-react/react-agent/main.py --version v3 --db 04-agent-fundamentals/03-react/react-agent/demo.sqlite --run-id lesson-1 --resume
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
```

V1 两次模型决策、一条观察；V2 三次决策、两条观察。V3 第一个命令创建并暂停，第二个命令在新进程续跑；同一 run 再创建被拒绝。SQLite 文件是学习数据，不含真实凭据。再次演练用新 run_id；不要覆盖已有学习状态。

## 执行链

模型候选 → 校验结构 → 保存 pending → 校验工具/参数 → 工具 → 有界 Observation → 保存结果并清 pending → 再决策。公开事件只记录摘要、调用与状态，不记录完整私有推理。

## 恢复与边界

- pending 先保存，工具完成后 observation 与清 pending 同一快照；只读结果可在崩溃后重放。
- 轮数、fixture 用量、尝试次数与绝对截止时间保留；恢复不重置预算。取消保存 paused 并向上抛出。
- `owner` 只是本地可信调用方的范围键，不是身份认证。生产需服务端认证、租户绑定、加密/保留期。
- SQLite 只支持单执行者演示；未实现租约/CAS/多 worker 竞争安全。不能并发恢复同一 run。
- 只读工具才允许；没有写工具审批、外部副作用 exactly-once 或 OS 沙箱。生产写操作需要稳定业务幂等、状态查询、事务与审批。
- 每次模型调用预留 10 fixture Token，仅与 FakeModel 契约匹配。真实模型需供应商能力/实际用量、输出限制、价格与原子预留。
- 内核限制消息数，未实现语义压缩；真实 Prompt、引用业务验证、网络检索和模型路由仍是独立练习。

## 验收

- [ ] 三版正常路径有明确结果与调用 ID。
- [ ] 未知工具、额外参数、危险表达式被拒绝。
- [ ] 暂时只读故障有限重试，参数错误可观察后纠正。
- [ ] 暂停/取消/新实例恢复不丢 pending 与计数，错误 owner 拒绝。
- [ ] 最大轮数、预算、时限、重复调用 ID 与模型错误都有测试。
- [ ] 能说明本地演示与生产系统的差距。

[ReAct 课程](../README.md)
