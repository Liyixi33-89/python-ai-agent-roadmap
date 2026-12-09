---
title: RAG 知识库系统
stage: rag
kind: index
level: intermediate
estimated_time: 0h
prerequisites:
  []
tags: [Python]
status: not_started
---

# RAG 知识库系统

## 阶段目标

第7～9周，交付：有引用的知识库。解析/生命周期、BM25/向量、ACL、引用/拒答与固定评测集。

## 学习顺序

- [RAG 工作流程](01-rag-fundamentals.md)（1.5h）
- [文档加载与入库边界](02-document-loading.md)（1h）
- [文档解析与来源](03-document-parsing.md)（2h）
- [文本切分与重叠](04-chunking.md)（2h）
- [Embedding 与相似度](05-embedding.md)（2h）
- [向量索引与生命周期](06-vector-database.md)（2h）
- [检索策略与候选集](07-vector-search.md)（2h）
- [BM25 词法检索](08-bm25.md)（1h）
- [混合检索与融合](09-hybrid-search.md)（2h）
- [重排与上下文选择](10-reranking.md)（1.5h）
- [查询改写与优化](11-query-rewrite.md)（2h）
- [RAG 评估与拒答](12-rag-evaluation.md)（2h）
- [高级 RAG 与消融](13-advanced-rag.md)（1h）


## 学习任务

- [ ] 先修能力与本节练习有证据。
- [ ] 正常、边界、故障和权限负例分别验证。
- [ ] 记录版本与真实环境；不默认安装依赖。

## 阶段项目

沿用一个知识库/研究Agent，从模型服务逐步扩展到长期任务与部署。外部浏览器/编码/模型/数据库实验先具备授权环境，不把离线假模型作为真实集成。

## 阶段验收

解析/生命周期、BM25/向量、ACL、引用/拒答与固定评测集。能独立运行当前切片，报告失败与未覆盖条件。

[36周计划](../00-roadmap/learning-schedule.md) · [总入口](../README.md)
