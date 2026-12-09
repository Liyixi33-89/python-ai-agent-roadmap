---
title: 练习：并发任务执行器
stage: python-foundation
kind: exercise
level: beginner
estimated_time: 3h
prerequisites:
  - 01-python-foundation/07-asyncio.md
tags: [Python]
status: not_started
---

# 练习：并发任务执行器

## 输入与范围

输入任务列表，每项含 task_id、delay、timeout；不调用外部网络。输出按 task_id 标识的 success/error 结果及峰值并发。先用标准库实现，再在授权环境用 Pydantic 校验输入。

## 要求

- 并发数可配置且大于零；不把所有失败压成一条全局错误。
- 单项超时与整批截止时间分别处理，父取消后收尾子任务。
- 正常结果与错误均可序列化，不含敏感输入或 traceback。

## 验收

- [ ] 5 项任务、并发 2 时观测峰值不超过 2。
- [ ] 超时项返回安全错误，其他项按策略完成。
- [ ] 非法并发数、重复 task_id、负时间被拒绝。
- [ ] 父取消后没有待运行的子任务。

[示例](../examples/async_tasks.py) · [阶段](../README.md)
