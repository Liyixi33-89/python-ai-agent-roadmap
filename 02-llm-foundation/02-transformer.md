---
title: Transformer 推理机制
stage: llm-foundation
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 02-llm-foundation/01-llm-basics.md
tags: [Python, llm-development]
status: not_started
---

# Transformer 推理机制

## 1. 学习目标

- 能解释Transformer 推理机制的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

注意力根据查询与键的关联汇总值；位置编码提供顺序信息。生成模型通过因果掩码避免看到未来 Token。

## 3. 核心知识点

理解 embedding→attention/MLP→logits→采样；区分 prefill 与 decode，KV cache 节约重复计算但占显存。无需从零训练模型。

## 4. Python 代码实践

从[可运行机制示例](examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

画出一次输入与两步生成的张量流，解释长输入对首 Token 延迟和缓存的影响。

### 练习二：失败与边界

说明上下文长度不等于可靠记忆长度，远处约束仍需测试。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

学习 Agent 必须推导全部训练公式吗？不必，先能解释接口能力、延迟与输入限制。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#llm)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
