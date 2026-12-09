---
title: 服务安全与商业边界
stage: agent-engineering
kind: lesson
level: advanced
estimated_time: 2h
prerequisites:
  - 08-agent-engineering/07-observability.md
  - 04-agent-fundamentals/11-guardrails/03-permission-control.md
tags: [Python, engineering]
status: not_started
---

# 服务安全与商业边界

## 1. 学习目标

- 能解释服务安全与商业边界的输入、输出与适用边界。
- 能完成下述实现并保留正常与失败测试证据。

## 2. 核心概念

安全由身份、数据、执行、网络和运维多层组成；模型护栏只能是附加检测。

## 3. 核心知识点

认证绑定租户，API/索引/记忆/检查点/工具均强制 ACL；密钥轮换、审计、配额、数据保留与删除。URL 抓取防 SSRF。

## 4. Python 代码实践

从[可运行机制示例](../04-agent-fundamentals/examples/basic_agent.py)观察输入、输出和失败分支。此示例是标准库离线基线，不声称实现本节全部框架/供应商功能。

在知识库根目录运行：

```powershell
python 04-agent-fundamentals/examples/basic_agent.py
```

记录实际输出与对应机制，再按本节要求扩展；框架、数据库或真实 API 实验在已有或另行授权环境完成，并记录版本、运行命令及集成证据。

## 5. 实战练习

### 练习一：最小实现

建立威胁模型，写路径穿越、跨租户、注入、审批重放和费用滥用测试；定义上线责任人与响应流程。

### 练习二：失败与边界

用户伪造 tenant_id、工具泄密、共享缓存、任意外链与恶意文件。

对每个适用负例明确预期结果，保存输入、断言与安全日志；不以人工看起来正常代替测试。

## 6. 常见问题

有 API token 就可传全部用户资料给模型吗？不，需来源授权、最小化与供应商数据政策核验。

## 7. 学习验收

- [ ] 能解释本节机制以及不负责的边界。
- [ ] 最小实现可独立运行，保留命令、环境与结果证据。
- [ ] 失败与边界练习有明确断言且已通过。
- [ ] 说明与知识库 Agent 主项目的关系及未覆盖的集成限制。

## 8. 扩展阅读

[对应官方入口](../10-resources/official-docs.md#engineering)。使用时核验所选版本；本讲义未实时核验外部 API。

## 9. 学习总结

由学习者完成后填写：核心理解、证据路径、失败根因、仍未解决的问题、下一步。验收未通过保持 `in_progress` 或标记 `blocked`，不要预填完成。
