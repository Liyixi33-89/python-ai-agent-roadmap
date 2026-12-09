"""以独立子进程运行分层项目测试，避免通用模块名污染。"""

from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ReactSuiteTests(unittest.TestCase):
    def test_react_project_suite(self):
        result = subprocess.run([sys.executable, "-m", "unittest", "discover", "-s", "04-agent-fundamentals/03-react/react-agent/tests", "-v"], cwd=ROOT, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
