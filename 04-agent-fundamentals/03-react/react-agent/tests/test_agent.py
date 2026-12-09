"""跨实例恢复、暂时故障、参数纠正与预算负例。"""

import asyncio
from dataclasses import asdict
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest

PROJECT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT))
from agent import Agent
from llm import Decision, ToolCall
from state import SQLiteStore
from tools.registry import Registry, Tool, TransientToolError


class AgentTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix=".test-react-", dir=PROJECT)
        self.addCleanup(self.temp.cleanup)
        self.store = SQLiteStore(Path(self.temp.name) / "state.sqlite")

    async def test_versions(self):
        for mode, expected in [("v1", 2), ("v2", 3), ("v3", 3)]:
            result = await Agent().run(mode=mode)
            self.assertEqual(result.reason, "completed")
            self.assertEqual(result.rounds, expected)
            calls = [message["tool_call_id"] for message in result.messages if message["role"] == "tool"]
            self.assertEqual(len(calls), expected - 1)
            self.assertEqual(len(set(calls)), len(calls))

    async def test_pause_and_new_instance_resume(self):
        first = await Agent(store=self.store).run(mode="v3", step_limit=1)
        self.assertEqual(first.phase, "paused")
        self.assertEqual(first.rounds, 1)
        second = await Agent(store=SQLiteStore(self.store.path)).run(resume=True)
        self.assertEqual(second.reason, "completed")
        self.assertEqual(second.rounds, 3)
        self.assertEqual(second.fixture_tokens, 30)
        self.assertEqual(first.deadline, second.deadline)

    async def test_separate_process_resume(self):
        command = [sys.executable, str(PROJECT / "main.py"), "--version", "v3", "--db", str(self.store.path), "--run-id", "process-run"]
        first = subprocess.run(command + ["--step-limit", "1"], cwd=PROJECT, capture_output=True, text=True, timeout=10)
        self.assertEqual(first.returncode, 0, first.stderr)
        paused = self.store.load("process-run", "local-user")
        self.assertEqual(paused.phase, "paused")
        second = subprocess.run(command + ["--resume"], cwd=PROJECT, capture_output=True, text=True, timeout=10)
        self.assertEqual(second.returncode, 0, second.stderr)
        result = self.store.load("process-run", "local-user")
        self.assertEqual(result.reason, "completed")
        self.assertEqual(result.fixture_tokens, 30)
        self.assertEqual(result.deadline, paused.deadline)

    async def test_wrong_owner_and_duplicate_run(self):
        await Agent(store=self.store).run(mode="v3", step_limit=1)
        with self.assertRaises(PermissionError):
            await Agent(store=self.store).run(resume=True, owner="other")
        with self.assertRaises(ValueError):
            await Agent(store=self.store).run(mode="v3")

    async def test_terminal_resume_does_not_execute(self):
        first = await Agent(store=self.store).run(mode="v3")
        second = await Agent(store=self.store).run(resume=True)
        self.assertEqual(asdict(first), asdict(second))

    async def test_limits_and_expired_resume(self):
        self.assertEqual((await Agent().run(max_rounds=1)).reason, "max_rounds")
        result = await Agent().run(budget=5)
        self.assertEqual(result.reason, "budget_exceeded")
        self.assertEqual(result.rounds, 0)
        state = await Agent(store=self.store).run(mode="v3", step_limit=1)
        state.deadline = time.time() - 1
        self.store.save(state)
        self.assertEqual((await Agent(store=self.store).run(resume=True)).reason, "timeout")

    async def test_transient_error_then_success(self):
        calls = 0

        async def flaky(query):
            nonlocal calls
            calls += 1
            if calls == 1:
                raise TransientToolError("private error detail")
            return {"found": True}

        registry = Registry([Tool("search_notes", "query", flaky)])
        state = await Agent(store=self.store, registry=registry).run(mode="v3", step_limit=1)
        self.assertEqual(calls, 2)
        self.assertEqual(state.messages[-1]["observation"]["attempts"], 2)
        self.assertNotIn("private", str(state.events))

    async def test_parameter_error_corrected_via_observation(self):
        class CorrectingModel:
            async def decide(self, state):
                observations = [message for message in state.messages if message["role"] == "tool"]
                if not observations:
                    return Decision(call=ToolCall("bad", "calculator", {"expression": "1/0"}))
                if len(observations) == 1:
                    self.assert_error = observations[0]["observation"]["status"]
                    return Decision(call=ToolCall("fixed", "calculator", {"expression": "4/2"}))
                return Decision(final="结果为2")

        model = CorrectingModel()
        state = await Agent(model=model).run()
        self.assertEqual(model.assert_error, "error")
        self.assertEqual(state.reason, "completed")
        self.assertEqual(state.messages[-2]["observation"]["data"]["value"], 2)

    async def test_cancel_pending_and_resume(self):
        started = asyncio.Event()

        async def slow(query):
            started.set()
            await asyncio.sleep(10)
            return {"found": True}

        registry = Registry([Tool("search_notes", "query", slow)])
        task = asyncio.create_task(Agent(store=self.store, registry=registry).run(mode="v3"))
        await started.wait()
        task.cancel()
        with self.assertRaises(asyncio.CancelledError):
            await task
        snapshot = self.store.load("demo", "local-user")
        self.assertEqual(snapshot.phase, "paused")
        self.assertIsNotNone(snapshot.pending)
        self.assertEqual(snapshot.attempted, 1)
        result = await Agent(store=self.store).run(resume=True)
        self.assertEqual(result.reason, "completed")
        self.assertEqual(result.fixture_tokens, 30)
        self.assertEqual(result.messages[2]["observation"]["attempts"], 2)

    async def test_duplicate_call_and_model_error(self):
        class Duplicate:
            async def decide(self, state):
                return Decision(call=ToolCall("same", "calculator", {"expression": "1"}))

        self.assertEqual((await Agent(model=Duplicate()).run()).reason, "invalid_call")

        class Broken:
            async def decide(self, state):
                raise RuntimeError("secret detail")

        state = await Agent(model=Broken()).run()
        self.assertEqual(state.reason, "model_error")
        self.assertNotIn("secret", str(state.events))

    async def test_invalid_snapshot_version(self):
        state = await Agent(store=self.store).run(step_limit=1)
        with self.store.transaction() as connection:
            connection.execute("UPDATE runs SET snapshot=?", (state.to_json().replace('"schema_version": 1', '"schema_version": 2'),))
        with self.assertRaises(ValueError):
            self.store.load("demo", "local-user")


if __name__ == "__main__":
    unittest.main()
