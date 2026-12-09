---
title: V3 错误恢复与持久化
stage: agent-fundamentals
kind: exercise
level: intermediate
estimated_time: 2h
prerequisites: [04-agent-fundamentals/03-react/09-react-implementation.md]
tags: [Python, Agent]
status: not_started
---

# V3 错误恢复与持久化

## 输入与交付

临时只读错误有限重试、参数错误观察纠正、暂停新进程恢复，owner/version/预算保留。

## 运行基线

阅读[项目说明](../react-agent/README.md)，按 V1～V3 命令运行。基线使用假模型和本地资料，不调用实际搜索服务。

## 验收

- [ ] 独立实现并运行正常路径，结果有工具/观察事件证据。
- [ ] 覆盖错误参数、未知工具、最大轮数、预算和总超时中的适用项。
- [ ] V3 恢复不重置轮数/截止时间/预算，跨 owner 恢复拒绝。
- [ ] 明确只读重放与生产写入幂等、隔离和真实模型的区别。

[ReAct 模块](../README.md)
