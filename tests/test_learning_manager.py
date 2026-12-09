"""知识库管理器与完整文档的回归测试。"""

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("learning_manager", ROOT / "scripts/learning_manager.py")
assert spec is not None and spec.loader is not None
manager = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = manager
spec.loader.exec_module(manager)


def document(title="Test", *, kind="guide", status="not_started", deps=(), body="# Test\n"):
    return "\n".join([
        "---", f"title: {title}", "stage: roadmap", f"kind: {kind}", "level: beginner",
        "estimated_time: 1h", "prerequisites: [" + ", ".join(deps) + "]",
        "tags: [Python]", f"status: {status}", "---", body,
    ])


class ParserTests(unittest.TestCase):
    def test_inline_and_block_lists(self):
        text = document().replace("prerequisites: []", "prerequisites:\n  - first.md\n  - second.md")
        data, body = manager.parse_frontmatter(text)
        self.assertEqual(data["prerequisites"], ["first.md", "second.md"])
        self.assertEqual(data["tags"], ["Python"])
        self.assertIn("# Test", body)

    def test_bom_and_crlf(self):
        data, _ = manager.parse_frontmatter("\ufeff" + document().replace("\n", "\r\n"))
        self.assertEqual(data["title"], "Test")

    def test_empty_indented_list(self):
        data, _ = manager.parse_frontmatter(document().replace("prerequisites: []", "prerequisites:\n  []"))
        self.assertEqual(data["prerequisites"], [])

    def test_missing_frontmatter(self):
        with self.assertRaisesRegex(ValueError, "missing frontmatter"):
            manager.parse_frontmatter("# No metadata")

    def test_duplicate_key(self):
        with self.assertRaisesRegex(ValueError, "duplicate"):
            manager.parse_frontmatter(document().replace("title: Test", "title: Test\ntitle: Again"))

    def test_unsupported_yaml_object(self):
        with self.assertRaises(ValueError):
            manager.parse_frontmatter(document().replace("tags: [Python]", "tags: {Python: yes}"))

    def test_ignore_fenced_links(self):
        clean = manager.without_code("# Title\n```md\n[x](missing.md)\n```\n[real](ok.md)")
        self.assertNotIn("missing.md", clean)
        self.assertIn("ok.md", clean)


class ValidationTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix=".test-manager-", dir=ROOT)
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)

    def put(self, path, content):
        target = self.root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(content, encoding="utf-8")

    def errors(self):
        return manager.validate(self.root)[1]

    def test_valid_minimal_document(self):
        self.put("README.md", document())
        self.assertEqual(self.errors(), [])

    def test_missing_link_and_anchor(self):
        self.put("README.md", document(body="[broken](missing.md)\n[anchor](target.md#missing)"))
        self.put("target.md", document())
        errors = self.errors()
        self.assertTrue(any("local link" in error for error in errors))
        self.assertTrue(any("local anchor" in error for error in errors))

    def test_escaping_link(self):
        self.put("README.md", document(body="[outside](../README.md)"))
        self.assertTrue(any("escaping local link" in error for error in self.errors()))

    def test_valid_anchor_and_code_link(self):
        self.put("README.md", document(body="[anchor](target.md#python)\n[code](example.py)"))
        self.put("target.md", document(body="## python\n"))
        self.put("example.py", "answer = 42\n")
        self.assertEqual(self.errors(), [])

    def test_missing_dependency(self):
        self.put("README.md", document(deps=["missing.md"]))
        self.assertTrue(any("prerequisite" in error for error in self.errors()))

    def test_cycle(self):
        self.put("a.md", document(deps=["b.md"]))
        self.put("b.md", document(deps=["a.md"]))
        self.assertTrue(any("dependency cycle" in error for error in self.errors()))

    def test_completed_before_dependency(self):
        self.put("a.md", document(status="completed", deps=["b.md"]))
        self.put("b.md", document())
        self.assertTrue(any("completed before" in error for error in self.errors()))

    def test_invalid_status_and_missing_section(self):
        self.put("a.md", document(kind="lesson", status="done"))
        errors = self.errors()
        self.assertTrue(any("invalid status" in error for error in errors))
        self.assertEqual(sum("missing lesson section" in error for error in errors), 9)

    def test_python_syntax(self):
        self.put("README.md", document())
        self.put("bad.py", "def broken(\n")
        self.assertTrue(any("Python syntax error" in error for error in self.errors()))

    def test_recommendation_filters(self):
        for path, status, deps in [("a.md", "completed", []), ("b.md", "in_progress", ["a.md"]), ("c.md", "not_started", ["a.md"]), ("d.md", "not_started", ["b.md"]), ("e.md", "blocked", [])]:
            self.put(path, document(kind="lesson", status=status, deps=deps))
        self.put("README.md", document())
        docs, errors = manager.load_documents(self.root)
        self.assertEqual(errors, [])
        self.assertEqual([doc.path for doc in manager.recommendations(docs, 5)], ["b.md", "c.md"])
        self.assertEqual(len(manager.lessons(docs)), 5)
        self.assertEqual(len(manager.recommendations(docs, 1)), 1)


class RepositoryTests(unittest.TestCase):
    def test_complete_knowledge_base(self):
        docs, errors = manager.validate(ROOT)
        self.assertEqual(errors, [], "\n".join(errors))
        self.assertGreaterEqual(len(manager.lessons(docs)), 152)
        self.assertGreaterEqual(len(docs), 232)
        self.assertIn("00-roadmap/prerequisites.md", docs)
        self.assertIn("09-projects/03-data-analysis-agent/acceptance.md", docs)
        self.assertTrue(all(doc.metadata["kind"] == "guide" for name, doc in docs.items() if name.startswith("05-agent-design-patterns/") and not name.endswith("README.md")))
        react_lessons = [doc for name, doc in docs.items() if name.startswith("04-agent-fundamentals/03-react/") and doc.metadata["kind"] == "lesson"]
        self.assertEqual(len(react_lessons), 11)
        self.assertIn("01-python-foundation/01-python-basics.md", docs)
        self.assertIn("04-agent-fundamentals/02-agent-loop/01-agent-loop-basics.md", docs)
        for doc in manager.recommendations(docs, 5):
            self.assertIn(doc.metadata["status"], {"not_started", "in_progress"})
            self.assertTrue(all(docs[dep].metadata["status"] == "completed" for dep in doc.metadata["prerequisites"]))


if __name__ == "__main__":
    unittest.main()
