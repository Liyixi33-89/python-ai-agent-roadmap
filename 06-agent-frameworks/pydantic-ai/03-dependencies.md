---
title: Dependencies 与资源生命周期
stage: agent-frameworks
kind: lesson
level: intermediate
estimated_time: 1.5h
prerequisites:
  - 06-agent-frameworks/pydantic-ai/02-tools.md
tags: [Python, agent-frameworks]
status: not_started
---

# Dependencies 与资源生命周期

## 1. 学习目标

- 能解释Dependencies 与资源生命周期的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

依赖注入传入数据库、HTTP 客户端、身份与预算等运行能力，便于测试替换并避免全局状态共享。

## 3. 核心知识点

依赖以最小权限接口暴露；身份由服务端认证创建。资源启动时创建关闭时回收，按任务隔离变化状态。

## 4. Python 代码实践

从[可运行机制示例](../../02-llm-foundation/examples/model_client.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 02-llm-foundation/examples/model_client.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

构造包含只读检索与预算的依赖类型，用内存替身测试两个租户并发互不影响。

### 练习二：失败与边界

全局客户身份被覆盖、连接未关闭、取消时依赖泄漏。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

把 token 塞依赖后暴露工具安全吗？凭据只能留执行层，不写入模型消息或工具结果。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../../10-resources/official-docs.md#pydanticai)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
