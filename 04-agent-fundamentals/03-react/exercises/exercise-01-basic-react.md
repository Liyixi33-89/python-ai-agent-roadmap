---
title: V1 单工具 ReAct
stage: agent-fundamentals
kind: exercise
level: intermediate
estimated_time: 2h
prerequisites: [04-agent-fundamentals/03-react/09-react-implementation.md]
tags: [Python, Agent]
status: not_started
---

# V1 单工具 ReAct

## 输入与交付

只注册 calculator，验证一次工具观察后最终答复，算术不使用 eval。

## 运行基线

阅读[项目说明](../react-agent/README.md)，按 V1～V3 命令运行。基线使用假模型和本地资料，不调用实际搜索服务。

## 验收

- [ ] 独立实现并运行正常路径，结果有工具/观察事件证据。
- [ ] 覆盖错误参数、未知工具、最大轮数、预算和总超时中的适用项。
- [ ] V3 恢复不重置轮数/截止时间/预算，跨 owner 恢复拒绝。
- [ ] 明确只读重放与生产写入幂等、隔离和真实模型的区别。

[ReAct 模块](../README.md)
