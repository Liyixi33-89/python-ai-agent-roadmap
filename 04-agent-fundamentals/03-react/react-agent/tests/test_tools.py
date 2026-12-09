"""工具 Schema、白名单、安全算术与观察边界。"""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from execution.observation import bounded_data
from llm import ToolCall
from tools.calculator import calculate
from tools.registry import Registry, Tool, ToolRejected, build_registry


class ToolTests(unittest.TestCase):
    def test_calculator(self):
        self.assertEqual(calculate("(2+3)*4"), 20)
        self.assertEqual(calculate("-4/2"), -2)
        for value in ["eval('1')", "2**1000", "True+1", "1e309", "1e12*2", "[1,2]"]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                calculate(value)

    def test_registration(self):
        registry = build_registry("v1")
        self.assertEqual(list(registry.tools), ["calculator"])
        self.assertFalse(registry.tools["calculator"].schema()["additionalProperties"])
        with self.assertRaises(ValueError):
            Registry([registry.tools["calculator"], registry.tools["calculator"]])
        with self.assertRaises(ValueError):
            Registry([Tool("writer", "path", registry.tools["calculator"].handler, readonly=False)])

    def test_unknown_and_invalid_arguments(self):
        registry = build_registry("v2")
        for call in [ToolCall("a", "shell", {}), ToolCall("b", "calculator", {"expression": "1", "extra": 1}), ToolCall("c", "calculator", {"expression": True})]:
            with self.assertRaises(ToolRejected):
                registry.validate(call)

    def test_output_bound(self):
        self.assertEqual(bounded_data({"value": 1}), {"value": 1})
        with self.assertRaises(ValueError):
            bounded_data({"text": "x" * 5000})
        with self.assertRaises(ValueError):
            bounded_data({"value": float("inf")})


if __name__ == "__main__":
    unittest.main()
