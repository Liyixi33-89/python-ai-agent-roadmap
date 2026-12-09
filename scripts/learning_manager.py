"""无第三方依赖的 Markdown 校验、进度统计与先修任务推荐。"""

import argparse
import ast
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit


ROOT = Path(__file__).resolve().parents[1]
STATUSES = {"not_started", "in_progress", "completed", "blocked"}
KINDS = {"index", "guide", "lesson", "exercise", "project", "resource", "log", "template"}
STAGES = {"roadmap", "python-foundation", "llm-foundation", "rag", "agent-fundamentals", "agent-design-patterns", "agent-frameworks", "multi-agent", "advanced-systems", "agent-engineering", "projects", "resources", "progress"}
LEVELS = {"beginner", "intermediate", "advanced"}
REQUIRED = {"title", "stage", "kind", "level", "estimated_time", "prerequisites", "tags", "status"}
LESSON_HEADINGS = ("学习目标", "核心概念", "核心知识点", "Python 代码实践", "实战练习", "常见问题", "学习验收", "扩展阅读", "学习总结")


@dataclass
class Document:
    path: str
    metadata: dict[str, object]
    body: str


def scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    if not value or value.startswith(("{", "&", "*", "|", ">")) or " #" in value:
        raise ValueError("unsupported frontmatter scalar")
    return value


def inline_list(value: str) -> list[str]:
    if not value.endswith("]"):
        raise ValueError("unterminated frontmatter list")
    inside = value[1:-1].strip()
    return [] if not inside else [scalar(item) for item in inside.split(",")]


def parse_frontmatter(text: str) -> tuple[dict[str, object], str]:
    lines = text.lstrip("\ufeff").splitlines()
    if not lines or lines[0] != "---":
        raise ValueError("missing frontmatter")
    try:
        end = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("frontmatter closing delimiter missing") from exc
    data: dict[str, object] = {}
    pending: str | None = None
    for line in lines[1:end]:
        if not line.strip():
            continue
        if line.startswith("  "):
            if pending is None or not isinstance(data[pending], list):
                raise ValueError("unexpected frontmatter indentation")
            value = line.strip()
            if value == "[]" and not data[pending]:
                pending = None
                continue
            if not value.startswith("- "):
                raise ValueError("only block string lists are supported")
            data[pending].append(scalar(value[2:]))
            continue
        match = re.fullmatch(r"([a-z_]+):\s*(.*)", line)
        if not match:
            raise ValueError("unsupported frontmatter syntax")
        key, value = match.groups()
        if key in data:
            raise ValueError(f"duplicate frontmatter key: {key}")
        pending = None
        if not value:
            data[key] = []
            pending = key
        elif value.startswith("["):
            data[key] = inline_list(value)
        else:
            data[key] = scalar(value)
    return data, "\n".join(lines[end + 1 :])


def without_code(body: str) -> str:
    kept: list[str] = []
    fence: str | None = None
    for line in body.splitlines():
        match = re.match(r"^\s*(`{3,}|~{3,})", line)
        if match:
            marker = match.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            kept.append(line)
    return "\n".join(kept)


def load_documents(root: Path) -> tuple[dict[str, Document], list[str]]:
    documents: dict[str, Document] = {}
    errors: list[str] = []
    for path in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in path.relative_to(root).parts):
            continue
        relative = path.relative_to(root).as_posix()
        try:
            if not path.resolve().is_relative_to(root.resolve()):
                raise ValueError("document escapes knowledge root")
            metadata, body = parse_frontmatter(path.read_text(encoding="utf-8-sig"))
            documents[relative] = Document(relative, metadata, body)
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(f"{relative}: {exc}")
    if not documents:
        errors.append("no readable Markdown documents")
    return documents, errors


def validate(root: Path) -> tuple[dict[str, Document], list[str]]:
    documents, errors = load_documents(root)
    root = root.resolve()
    graph: dict[str, list[str]] = {}
    for name, doc in documents.items():
        data = doc.metadata
        for key in REQUIRED - data.keys():
            errors.append(f"{name}: missing metadata {key}")
        for key, choices in (("stage", STAGES), ("kind", KINDS), ("level", LEVELS), ("status", STATUSES)):
            value = data.get(key)
            if not isinstance(value, str) or value not in choices:
                errors.append(f"{name}: invalid {key}")
        if not isinstance(data.get("title"), str) or not data["title"].strip():
            errors.append(f"{name}: invalid title")
        if not isinstance(data.get("estimated_time"), str) or not re.fullmatch(r"\d+(?:\.\d+)?h", data["estimated_time"]):
            errors.append(f"{name}: invalid estimated_time")
        tags = data.get("tags")
        if not isinstance(tags, list) or not tags or any(not isinstance(tag, str) or not tag for tag in tags):
            errors.append(f"{name}: tags must be a nonempty string list")
        dependencies = data.get("prerequisites")
        graph[name] = []
        if not isinstance(dependencies, list):
            errors.append(f"{name}: prerequisites must be a list")
        else:
            for dep in dependencies:
                if not isinstance(dep, str) or "\\" in dep or dep.startswith("/") or ".." in dep.split("/") or not dep.endswith(".md") or dep not in documents:
                    errors.append(f"{name}: invalid or missing prerequisite {dep!r}")
                    continue
                graph[name].append(dep)
                if data.get("status") == "completed" and documents[dep].metadata.get("status") != "completed":
                    errors.append(f"{name}: completed before prerequisite {dep}")
        clean = without_code(doc.body)
        if data.get("kind") == "lesson":
            for index, heading in enumerate(LESSON_HEADINGS, 1):
                if not re.search(rf"^## {index}\. {re.escape(heading)}\s*$", clean, re.MULTILINE):
                    errors.append(f"{name}: missing lesson section {index}: {heading}")
        for match in re.finditer(r"!?\[[^\]\n]*\]\(([^\s)]+)(?:\s+\"[^\"]*\")?\)", clean):
            href = match.group(1)
            parsed = urlsplit(href)
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            target = (root / name).parent / unquote(parsed.path)
            if not target.resolve().is_relative_to(root) or not target.exists():
                errors.append(f"{name}: missing or escaping local link {href}")
            elif parsed.fragment and target.suffix == ".md":
                target_name = target.resolve().relative_to(root).as_posix()
                target_doc = documents.get(target_name)
                if target_doc:
                    headings = re.findall(r"^#{1,6}\s+(.+)$", without_code(target_doc.body), re.MULTILINE)
                    anchors = {re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-") for heading in headings}
                    if unquote(parsed.fragment) not in anchors:
                        errors.append(f"{name}: missing local anchor {href}")

    colors: dict[str, int] = {}
    stack: list[str] = []

    def visit(name: str) -> None:
        colors[name] = 1
        stack.append(name)
        for dep in graph[name]:
            if colors.get(dep) == 1:
                errors.append("dependency cycle: " + " -> ".join(stack[stack.index(dep) :] + [dep]))
            elif colors.get(dep, 0) == 0:
                visit(dep)
        stack.pop()
        colors[name] = 2

    for name in graph:
        if colors.get(name, 0) == 0:
            visit(name)
    for path in root.rglob("*.py"):
        if any(part.startswith(".") or part == "__pycache__" for part in path.relative_to(root).parts):
            continue
        try:
            ast.parse(path.read_text(encoding="utf-8-sig"), filename=str(path))
        except (OSError, UnicodeError, SyntaxError) as exc:
            errors.append(f"{path.relative_to(root)}: Python syntax error: {exc}")
    return documents, errors


def lessons(documents: dict[str, Document]) -> list[Document]:
    return [doc for doc in documents.values() if doc.metadata.get("kind") == "lesson"]


def recommendations(documents: dict[str, Document], limit: int) -> list[Document]:
    ready = [doc for doc in lessons(documents) if doc.metadata["status"] in {"not_started", "in_progress"} and all(documents[dep].metadata["status"] == "completed" for dep in doc.metadata["prerequisites"])]
    return sorted(ready, key=lambda doc: (doc.metadata["status"] != "in_progress", doc.path))[:limit]


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Markdown 学习管理器（只读）")
    parser.add_argument("command", choices=("validate", "progress", "next"))
    parser.add_argument("--limit", type=int, default=5)
    args = parser.parse_args(argv)
    if args.limit < 1:
        parser.error("--limit 必须为正数")
    documents, errors = validate(ROOT)
    if errors:
        for error in errors:
            print("ERROR:", error)
        return 1
    course = lessons(documents)
    if args.command == "validate":
        print(f"PASS: {len(documents)} Markdown，{len(course)} 知识点；元数据/本地链接/依赖/结构/Python 语法通过。")
        print("外部 URL、真实模型与框架集成未由此校验。")
    elif args.command == "progress":
        counts = Counter(doc.metadata["status"] for doc in course)
        complete = counts["completed"]
        percentage = complete / len(course) * 100 if course else 0
        print(f"课程完成率：{complete}/{len(course)} ({percentage:.1f}%)")
        for status in sorted(STATUSES):
            print(f"  {status}: {counts[status]}")
        for stage in sorted({doc.metadata["stage"] for doc in course}):
            group = [doc for doc in course if doc.metadata["stage"] == stage]
            done = sum(doc.metadata["status"] == "completed" for doc in group)
            print(f"  {stage}: {done}/{len(group)}")
        print("仅统计 kind=lesson；能力与项目验收需要真实证据。")
    else:
        for doc in recommendations(documents, args.limit):
            print(f"{doc.path} | {doc.metadata['title']} | {doc.metadata['estimated_time']}")
        if not recommendations(documents, args.limit):
            print("没有满足先修条件的待学知识点；检查 blocked 记录或已完成课程。")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
