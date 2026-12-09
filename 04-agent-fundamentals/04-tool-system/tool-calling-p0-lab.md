---
title: P0 实战：安全 Tool Calling 执行层
stage: agent-fundamentals
kind: exercise
level: intermediate
estimated_time: 3h
prerequisites:
  - 02-llm-foundation/10-function-calling.md
  - 04-agent-fundamentals/04-tool-system/02-tool-schema.md
  - 04-agent-fundamentals/04-tool-system/08-tool-security.md
tags: [Agent, ToolCalling, Security, P0]
status: not_started
---

# P0 实战：安全 Tool Calling 执行层

## 核心原则

模型给出的 tool call 是不可信的执行请求，不是授权凭证。模型只能提出工具名和参数；应用服务端负责身份、租户、权限、审批、配额、幂等、超时和审计。绝不能接受模型自行提供的 user_id、tenant_id 或 role 作为授权依据。

## 执行流水线

1. 校验调用 ID、工具名和参数 JSON。
2. 使用服务端会话解析主体、租户和角色。
3. 检查工具白名单、Schema、字段范围和业务约束。
4. 对副作用工具执行权限判断和必要的人工审批。
5. 以服务端生成的幂等键执行；重复请求返回同一业务结果或明确冲突。
6. 设置超时、并发、速率、输出字节数和费用预算。
7. 将工具结果绑定原 `tool_call_id` 返回；错误信息脱敏并记录审计事件。

## Python 最小执行骨架

```python
from dataclasses import dataclass
from typing import Any, Callable


@dataclass(frozen=True)
class Principal:
    subject_id: str
    tenant_id: str
    permissions: frozenset[str]


@dataclass(frozen=True)
class Tool:
    name: str
    required_permission: str
    handler: Callable[[dict[str, Any], Principal], Any]
    side_effect: bool = False


class ToolError(Exception):
    pass


def execute_tool(
    *,
    call_id: str,
    name: str,
    arguments: object,
    principal: Principal,
    registry: dict[str, Tool],
    approved: bool = False,
) -> dict[str, Any]:
    if not isinstance(call_id, str) or not call_id.strip():
        raise ToolError("invalid_call_id")
    tool = registry.get(name) if isinstance(name, str) else None
    if tool is None:
        raise ToolError("unknown_tool")
    if not isinstance(arguments, dict):
        raise ToolError("arguments_must_be_object")
    if tool.required_permission not in principal.permissions:
        raise ToolError("permission_denied")
    if tool.side_effect and not approved:
        raise ToolError("approval_required")
    # 每个工具还必须在 handler 前执行严格 Schema 校验；
    # 不允许把模型参数中的身份字段覆盖 principal。
    result = tool.handler(arguments, principal)
    return {"tool_call_id": call_id, "name": name, "result": result}
```

此骨架刻意不实现 JSON Schema、持久幂等存储、审批服务和超时隔离；这些必须由具体应用补齐，不能把骨架当作生产安全组件。

## 必测攻击与异常用例

- 未注册工具名、大小写绕过、工具别名碰撞。
- 参数不是对象、缺必填字段、额外字段、类型错误、超长字符串和超大嵌套对象。
- 模型伪造其他用户/租户/角色字段；服务端身份必须保持不变。
- 跨租户资源 ID、越权读、越权写。
- 副作用工具未审批、审批过期、审批绑定了不同参数。
- 相同 call_id / 幂等键重放；不同参数复用同一幂等键。
- 工具超时、异常、输出过大、返回敏感字段。
- 工具输出包含提示注入文本；Observation 必须视为不可信数据。

## 验收标准

- 读操作与写操作权限分离；写操作默认要求审批策略。
- 授权在服务端执行，不依赖 Prompt 中的承诺。
- 参数 Schema 采用严格模式，默认拒绝未知字段。
- 所有结果关联原 call_id；错误可观测但不泄露密钥、堆栈或内部数据。
- 提供至少 10 个单元测试和 3 个跨租户/审批集成测试。
- 明确声明 mock 与真实工具的差异，并记录实际运行证据。

## 生产边界

生产执行器还需要速率限制、熔断、重试白名单、幂等存储、审计保留策略、密钥轮换、工具版本管理和人工紧急停止。重试只适用于可证明安全的幂等操作；不可对非幂等写操作盲目重试。
