---
title: 文档编写与执行规范
stage: roadmap
kind: guide
level: beginner
estimated_time: 0h
prerequisites: []
tags: [Markdown, Maintenance]
status: not_started
---

# 文档编写与执行规范

## 元数据约定

所有 Markdown 均以 UTF-8 编码，包含 frontmatter：

| 字段 | 含义与约束 |
|---|---|
| title | 非空标题 |
| stage | roadmap/python-foundation/llm-foundation/rag/agent-fundamentals/agent-design-patterns/agent-frameworks/multi-agent/advanced-systems/agent-engineering/projects/resources/progress |
| kind | index/guide/lesson/exercise/project/resource/log/template |
| level | beginner/intermediate/advanced |
| estimated_time | 非负小时数，例如 `1h`、`1.5h`；只包含阅读与局部练习，不包含完整阶段项目 |
| prerequisites | 知识库根目录相对路径，必须含 `.md`；不使用 `../` 或绝对路径 |
| tags | 单行字符串列表，或缩进的 `-` 列表 |
| status | not_started/in_progress/completed/blocked |

辅助脚本只支持此明确的 YAML 子集：标量、单行列表和块列表，不支持对象、锚点、多行字符串等任意 YAML。标题和标签避免 `#`、`,` 等需复杂转义的内容；单行列表中的逗号分隔条目。

## 优先级与任务记录

课程优先级统一以 [course-priority.md](00-roadmap/course-priority.md) 为准：P0 必学、P1 方向选学、P2 拓展了解。不要自行在 frontmatter 增加脚本尚不识别的字段；优先级由路线治理文档维护。学习过程使用 `templates/learning-task.md`，阶段结果使用 `templates/acceptance-report.md`。

## 文档结构

知识点使用 [统一模板](templates/knowledge-point.md) 的九节标题，不删除练习、常见问题、验收或总结。示例代码放 `examples/`；Markdown 只保留必要的 API 签名、命令和片段。练习须有输入、输出、失败情形与验收证据，不能只有“了解某技术”。

机制唯一真源放在 `04-agent-fundamentals/`，`05-agent-design-patterns/` 只维护选型索引（`kind: guide`），不复制 ReAct/Planning/Reflection 原理。分层项目可将代码放独立项目目录，必须注明离线替身与实际集成差距。

阶段 README 必须包括目标、顺序、任务、阶段项目、验收。项目固定包含 README、requirements、architecture、acceptance 四份文档。需求编号与验收编号对应，区分 MVP、选修和生产上线前置条件。

## 依赖与进度

- 依赖只表达真正的先修能力，保持有向无环图；阅读引用用普通 Markdown 链接。
- `completed` 表示知识点验收已满足且先修课程已完成；状态不由脚本自动修改。
- `blocked` 必须在 [知识缺口](11-progress/knowledge-gaps.md) 写明原因。
- 进度百分比是知识点计数，不等价于能力或项目完成率；证据与能力记录见技能矩阵和项目日志。

## AI Coding Agent 协作约定

详细执行契约以 [AGENTS.md](AGENTS.md) 为准，包含任务启动顺序、学习闭环、完成判定、权限边界和交付报告。Agent 必须只执行当前指定范围，不覆盖学习记录，不擅自安装依赖或访问未授权服务。API 密钥使用环境变量；日志、Markdown 和提交记录中禁止出现真实密钥。写操作和高权限工具必须明确边界；假模型不得冒充真实集成验证。框架示例应注明运行时版本、模型能力与运行命令；未联网核验的资源不得标注“最新”。

## 修改后自检

```powershell
python scripts/learning_manager.py validate
python -m unittest discover -s tests -v
```

检查本地链接、frontmatter、课程结构、依赖循环、示例引用和 Python 语法；外部链接的可用性需人工核验。测试未通过先修复，记录环境阻塞与未覆盖的边界，不宣称完成生产验收。
