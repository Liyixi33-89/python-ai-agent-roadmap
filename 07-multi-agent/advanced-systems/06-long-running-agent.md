---
title: 长任务、续跑与审批等待
stage: advanced-systems
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 06-agent-frameworks/langgraph/05-human-in-the-loop.md
  - 07-multi-agent/07-shared-memory.md
tags: [Python, advanced-agent]
status: not_started
---

# 长任务、续跑与审批等待

## 1. 学习目标

- 能解释长任务、任务租约、审批等待与可恢复状态的关系。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

长任务持久状态、租约、心跳、审批等待与恢复；暂停不是失败，恢复不能重置限额。

## 3. 核心知识点

任务版本、TTL/截止时间、CAS/lease、多worker互斥、幂等副作用、事件续传与人审。

## 4. Python 代码实践

运行[ReAct V3 暂停/恢复项目](../../04-agent-fundamentals/03-react/react-agent/README.md)，核对轮数、pending、尝试、预算和绝对截止时间。SQLite仅支持本地单执行者；生产任务租约、并发恢复和人工审批是本节需扩展的验收。

在知识库根目录运行：

```powershell
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

先运行V3暂停和新进程续跑，再设计生产任务claim/heartbeat/lease/version协议；审批等待持久化且不无限占用worker，恢复前重新检查动作、身份和有效期。

### 练习二：失败与边界

批准旧版本、重复消费、角色伪装批准者、超时和撤销后执行。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

Reviewer 输出 approved 就能发布吗？只有服务端验证的人类或明确授权主体才可批准。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#agent)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
