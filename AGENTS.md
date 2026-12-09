---
title: Coding Agent 项目协作约定
stage: roadmap
kind: guide
level: intermediate
estimated_time: 0h
prerequisites: []
tags: [Python, Agent]
status: not_started
---

# Coding Agent 项目协作约定

## 任务范围

本项目是Python AI Agent工程知识库。先读README、目标模块与需求，只实现用户当前指定范围；先原理后框架，不因目录存在就一次实现全部课程。

## 文档与唯一真源

知识点用CONTRIBUTING九节模板与Frontmatter；保留真实先修与验收。fundamentals解释机制，design-patterns只维护选型索引，不复制ReAct/Planning/Reflection。课程状态、总结、日志不可为了迁移被清空；扩展能力另行验收。

## 示例与安全

Python文件独立运行，写清命令、版本与预期结果。假模型/fixture不冒充真实LLM、检索、浏览器或费用计量。不擅自安装依赖、调用付费服务、运行危险桌面/文件/数据库操作。凭据只留执行层环境，不入提示、文档或日志。公开轨迹记录摘要/调用/结果/状态，不要求完整私有推理。

## 修改验证

在知识库根目录运行：

```powershell
python scripts/learning_manager.py validate
python -m unittest discover -s tests -v
python -m unittest discover -s 04-agent-fundamentals/03-react/react-agent/tests -v
```

本地通过不代表真实供应商兼容或商业上线；报告未覆盖的授权API/数据库/自动化环境。迁移同步本地链接、先修、命令、测试导入和索引。
