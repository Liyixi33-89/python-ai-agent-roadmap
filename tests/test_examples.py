"""离线示例的正常、边界、权限与取消测试。"""

import asyncio
import importlib.util
from pathlib import Path
import sys
import unittest


ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


execution = load("async_example", "01-python-foundation/examples/async_tasks.py")
models = load("model_example", "02-llm-foundation/examples/model_client.py")
retrieval = load("retrieval_example", "03-rag/examples/lexical_retrieval.py")
agent = load("agent_example", "04-agent-fundamentals/examples/basic_agent.py")


class ExecutionTests(unittest.IsolatedAsyncioTestCase):
    async def test_limited_concurrency_and_order(self):
        specs = [execution.TaskSpec(str(i), 0.005, 0.2) for i in range(5)]
        results, peak = await execution.run_tasks(specs, concurrency=2)
        self.assertLessEqual(peak, 2)
        self.assertEqual([result.task_id for result in results], [str(i) for i in range(5)])
        self.assertTrue(all(result.status == "success" for result in results))

    async def test_individual_timeout(self):
        results, _ = await execution.run_tasks([execution.TaskSpec("slow", 0.1, 0.005), execution.TaskSpec("ok", 0, 0.1)])
        self.assertEqual(results[0].error, "timeout")
        self.assertEqual(results[1].status, "success")

    async def test_total_timeout_cleans_children(self):
        with self.assertRaises(TimeoutError):
            await execution.run_tasks([execution.TaskSpec("slow", 10, 20)], total_timeout=0.005)
        self.assertFalse(any(task.get_name().startswith("learning-task:") for task in asyncio.all_tasks()))

    async def test_parent_cancel_cleans_children(self):
        task = asyncio.create_task(execution.run_tasks([execution.TaskSpec("slow", 10, 20)], total_timeout=30))
        await asyncio.sleep(0.005)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        self.assertFalse(any(child.get_name().startswith("learning-task:") for child in asyncio.all_tasks()))

    async def test_invalid_input(self):
        with self.assertRaises(ValueError):
            await execution.run_tasks([], concurrency=0)
        with self.assertRaises(ValueError):
            await execution.run_tasks([execution.TaskSpec("same", 0, 1), execution.TaskSpec("same", 0, 1)])
        self.assertEqual(await execution.run_tasks([]), ([], 0))


class ModelTests(unittest.IsolatedAsyncioTestCase):
    async def test_retry_and_unknown_usage(self):
        client = models.FakeClient(transient_failures=1)
        result = await models.call_model(client, "hello")
        self.assertEqual(client.calls, 2)
        self.assertIsNone(result.usage)

    async def test_retry_exhaustion(self):
        client = models.FakeClient(transient_failures=5)
        with self.assertRaises(models.TransientModelError):
            await models.call_model(client, "hello", max_attempts=2, backoff=0)
        self.assertEqual(client.calls, 2)

    async def test_permanent_error_not_retried(self):
        class Broken:
            calls = 0

            async def complete(self, message):
                self.calls += 1
                raise ValueError("invalid provider input")

        client = Broken()
        with self.assertRaises(ValueError):
            await models.call_model(client, "hello")
        self.assertEqual(client.calls, 1)

    async def test_total_deadline(self):
        with self.assertRaises(TimeoutError):
            await models.call_model(models.FakeClient(transient_failures=5), "hello", timeout=0.005, backoff=0.1)

    async def test_invalid_message(self):
        with self.assertRaises(ValueError):
            await models.call_model(models.FakeClient(), " ")

    async def test_fixture_usage_identified(self):
        result = await models.call_model(models.FakeClient(report_usage=True), "hello")
        self.assertEqual(result.usage.source, "fixture")


class RetrievalTests(unittest.TestCase):
    def test_tenant_filter(self):
        docs = [retrieval.Document("a", "tenant-a", "Agent", "tools"), retrieval.Document("b", "tenant-b", "Agent", "secret")]
        self.assertEqual([hit.source_id for hit in retrieval.retrieve("Agent", docs, "tenant-a")], ["a"])

    def test_deleted_latest_not_resurrected(self):
        docs = [retrieval.Document("a", "tenant", "Agent", "old", version=1), retrieval.Document("a", "tenant", "Agent", "deleted", version=2, deleted=True)]
        self.assertEqual(retrieval.retrieve("Agent", docs, "tenant"), [])

    def test_latest_and_unknown(self):
        docs = [retrieval.Document("a", "tenant", "Agent", "old", version=1), retrieval.Document("a", "tenant", "Agent", "new", version=2)]
        self.assertEqual(retrieval.retrieve("Agent", docs, "tenant")[0].version, 2)
        self.assertEqual(retrieval.retrieve("unknown", docs, "tenant"), [])
        self.assertEqual(retrieval.retrieve("", docs, "tenant"), [])

    def test_chinese_and_limit(self):
        self.assertIn("工具", retrieval.tokenize("工具权限"))
        with self.assertRaises(ValueError):
            retrieval.retrieve("query", [], "tenant", k=0)


class CalculatorTests(unittest.TestCase):
    def test_arithmetic(self):
        self.assertEqual(agent.calculate("(2 + 3) * 4"), 20)
        self.assertEqual(agent.calculate("-4 / 2"), -2)

    def test_unsafe_or_complex_input(self):
        for expression in ["__import__('os')", "2**1000", "True + 1", "1e309", "1e12 * 10", "[1, 2]", "", "1+" * 100 + "1"]:
            with self.subTest(expression=expression), self.assertRaises(ValueError):
                agent.calculate(expression)

    def test_zero_division(self):
        with self.assertRaises(ZeroDivisionError):
            agent.calculate("1 / 0")


class AgentTests(unittest.IsolatedAsyncioTestCase):
    async def test_multi_tool_completion(self):
        result = await agent.run_agent(agent.FakeModel(), "learn")
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.rounds, 2)
        self.assertEqual(sum(event["type"] == "tool_result" for event in result.events), 2)

    async def test_invalid_tools_and_arguments(self):
        for call, code in [(agent.ToolCall("a", "shell", {}), "unknown_tool"), (agent.ToolCall("b", "calculator", {"expression": "1", "extra": 1}), "invalid_arguments"), (agent.ToolCall("c", "calculator", {"expression": "eval('1')"}), "calculation_error")]:
            result = await agent.execute_tool(call)
            self.assertEqual(result["code"], code)

    async def test_max_rounds(self):
        class Loop:
            count = 0

            async def decide(self, messages):
                self.count += 1
                return agent.Decision(calls=(agent.ToolCall(str(self.count), "search_notes", {"query": "agent"}),))

        result = await agent.run_agent(Loop(), "loop", max_rounds=2)
        self.assertEqual(result.status, "max_rounds")

    async def test_duplicate_call_id(self):
        class Duplicate:
            async def decide(self, messages):
                return agent.Decision(calls=(agent.ToolCall("same", "calculator", {"expression": "1"}),))

        result = await agent.run_agent(Duplicate(), "loop")
        self.assertEqual(result.status, "invalid_call_id")

    async def test_budget_and_unknown_usage(self):
        result = await agent.run_agent(agent.FakeModel(), "learn", token_budget=5)
        self.assertEqual(result.status, "budget_exceeded")
        self.assertFalse(any(event["type"] == "tool_result" for event in result.events))

        class UnknownUsage:
            async def decide(self, messages):
                return agent.Decision(content="answer", fixture_tokens=None)

        self.assertEqual((await agent.run_agent(UnknownUsage(), "learn")).status, "usage_unknown")

    async def test_timeout_and_cancel(self):
        class Slow:
            async def decide(self, messages):
                await asyncio.sleep(10)
                return agent.Decision(content="answer")

        self.assertEqual((await agent.run_agent(Slow(), "learn", total_timeout=0.005)).status, "timeout")
        task = asyncio.create_task(agent.run_agent(Slow(), "learn", total_timeout=30))
        await asyncio.sleep(0.005)
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task

    async def test_invalid_decision(self):
        class Empty:
            async def decide(self, messages):
                return agent.Decision()

        self.assertEqual((await agent.run_agent(Empty(), "learn")).status, "invalid_decision")

    async def test_model_error_is_sanitized(self):
        class Broken:
            async def decide(self, messages):
                raise RuntimeError("sensitive provider detail")

        result = await agent.run_agent(Broken(), "learn")
        self.assertEqual(result.status, "model_error")
        self.assertNotIn("sensitive", str(result.events))

    async def test_untyped_model_response_rejected(self):
        class Untyped:
            async def decide(self, messages):
                return {"content": "not a validated Decision"}

        self.assertEqual((await agent.run_agent(Untyped(), "learn")).status, "invalid_decision")


if __name__ == "__main__":
    unittest.main()
