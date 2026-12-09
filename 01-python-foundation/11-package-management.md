---
title: 环境与包管理
stage: python-foundation
kind: lesson
level: beginner
estimated_time: 1.5h
prerequisites:
  - 01-python-foundation/01-python-basics.md
tags: [Python, python-foundation]
status: not_started
---

# 环境与包管理

## 1. 学习目标

- 能解释环境与包管理的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

虚拟环境隔离项目依赖，锁定版本提高可复现性；模块导入路径与当前工作目录不是同一个概念。

## 3. 核心知识点

学习 venv/pip/uv 的职责；区分运行与开发依赖。先查看现有环境，依赖安装必须另行授权，不修改系统 Python。

## 4. Python 代码实践

从[可运行机制示例](examples/async_tasks.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 01-python-foundation/examples/async_tasks.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

整理 src/tests/examples 的职责，写出 python -m 运行入口与环境复现说明；本仓库标准库示例先直接运行。

### 练习二：失败与边界

从不同工作目录启动示例，检查资源路径是否错误依赖当前目录。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

uv 是运行 Agent 必需的吗？不是，它是环境管理选择；可复现依赖与明确入口才是目标。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#python)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
