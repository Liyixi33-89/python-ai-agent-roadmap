"""受限 AST 算术，不使用 eval、不执行函数或幂运算。"""

import ast
import math
import operator


def calculate(expression: str) -> int | float:
    if not isinstance(expression, str) or not expression.strip() or len(expression) > 200:
        raise ValueError("invalid expression length")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, RecursionError) as exc:
        raise ValueError("invalid expression") from exc
    if len(list(ast.walk(tree))) > 64:
        raise ValueError("expression too complex")
    binary = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
    unary = {ast.UAdd: operator.pos, ast.USub: operator.neg}

    def visit(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            value = node.value
        elif isinstance(node, ast.BinOp) and type(node.op) in binary:
            value = binary[type(node.op)](visit(node.left), visit(node.right))
        elif isinstance(node, ast.UnaryOp) and type(node.op) in unary:
            value = unary[type(node.op)](visit(node.operand))
        else:
            raise ValueError("only literals and + - * / allowed")
        if not math.isfinite(value) or abs(value) > 1e12:
            raise ValueError("numeric limit exceeded")
        return value

    return visit(tree.body)


async def calculator(expression: str) -> dict:
    return {"value": calculate(expression), "source": "fixture"}
