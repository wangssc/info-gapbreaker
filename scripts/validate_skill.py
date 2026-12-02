#!/usr/bin/env python3
"""Validate the info-gap-breaker skill repository.

Only uses the Python standard library. Exit code 0 = pass, 1 = fail.

Usage:
    python scripts/validate_skill.py
    python scripts/validate_skill.py --root /path/to/repo
    python scripts/validate_skill.py --self-test
"""

from __future__ import annotations

import argparse
import re
import shutil
import sys
import tempfile
from pathlib import Path

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "LICENSE",
    "CONTRIBUTING.md",
    "references/decision-card.md",
    "references/research-playbook.md",
    "examples/douyin-video.md",
    "examples/tool-choice.md",
    "examples/content-plan.md",
    "examples/meta-case.md",
    "docs/skillhub-listing.md",
    "docs/launch-post.md",
    "docs/competitive-landscape.md",
    "docs/release-checklist.md",
    "evals/validation.md",
    "scripts/validate_skill.py",
    "scripts/build_skillhub_package.py",
    "scripts/check_cases.py",
]

REQUIRED_KEYWORDS = ["拆题", "四差", "决策卡", "用户拍板", "不适用"]
ALLOWED_FRONTMATTER_KEYS = {"name", "description"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
ABS_PATH_RE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]")
SECRET_PATTERNS = [
    ("sk" + "-", "possible API key prefix"),
    ("ghp" + "_", "possible GitHub token prefix"),
    ("token" + "=", "possible token assignment"),
    ("AK" + "IA", "possible AWS access key prefix"),
    ("xox" + "b-", "possible Slack token prefix"),
    ("-----BEGIN " + "PRIVATE KEY-----", "private key block"),
]
TEXT_SUFFIXES = {".md", ".txt", ".py", ".yml", ".yaml", ".json", ".toml"}
SKIP_DIRS = {".git", "__pycache__", ".pytest_cache", "dist", ".venv", "venv", "node_modules"}


class Report:
    def __init__(self) -> None:
        self.items: list[tuple[bool, str]] = []

    def check(self, ok: bool, label: str, detail: str = "") -> None:
        self.items.append((ok, f"{label}{(': ' + detail) if detail else ''}"))

    def info(self, label: str) -> None:
        self.items.append((True, label))

    def passed(self) -> int:
        return sum(1 for ok, _ in self.items if ok)

    def failed(self) -> int:
        return sum(1 for ok, _ in self.items if not ok)

    def print(self) -> None:
        for ok, label in self.items:
            print(("PASS  " if ok else "FAIL  ") + label)
        print()
        print(f"summary: {self.passed()} passed, {self.failed()} failed")


def read_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("\ufeff"):
        text = text[1:]
    return text


def split_frontmatter(text: str) -> tuple[dict[str, str], str, str | None]:
    """Return (frontmatter dict, body, error). Handles simple key: value pairs."""
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        return {}, text, "missing opening ---"
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, text, "missing closing ---"
    raw = lines[1:end]
    data: dict[str, str] = {}
    current_key = None
    for line in raw:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[:1].isspace() and current_key:
            data[current_key] += " " + line.strip()
            continue
        if ":" not in line:
            return data, "\n".join(lines[end + 1 :]), f"invalid frontmatter line: {line!r}"
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key] = value
        current_key = key
    body = "\n".join(lines[end + 1 :])
    return data, body, None


def collect_text_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.suffix.lower() in TEXT_SUFFIXES:
            files.append(path)
    return files


def relative_markdown_targets(text: str) -> list[str]:
    targets: list[str] = []
    for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
        target = match.group(1).strip()
        if target.startswith(("http://", "https://", "#", "mailto:")):
            continue
        target = target.split("#", 1)[0].strip()
        if target:
            targets.append(target)
    for match in re.finditer(r"`((?:references|examples|docs|scripts)/[^`\s]+)`", text):
        targets.append(match.group(1).strip())
    return sorted(set(targets))


def check_repo(root: Path) -> Report:
    report = Report()
    report.info(f"root: {root}")

    for name in REQUIRED_FILES:
        path = root / name
        report.check(path.is_file(), f"required file exists: {name}")

    skill_path = root / "SKILL.md"
    if not skill_path.is_file():
        report.check(False, "SKILL.md readable", "file missing")
        return report

    text = read_text(skill_path)
    frontmatter, body, error = split_frontmatter(text)
    if error:
        report.check(False, "frontmatter parses", error)
    else:
        report.check(True, "frontmatter parses")

    name = frontmatter.get("name", "")
    description = frontmatter.get("description", "")
    report.check(bool(name), "frontmatter has name")
    report.check(bool(NAME_RE.match(name)), "name is lowercase-hyphen format", name)
    report.check(1 <= len(name) <= 64, "name length 1-64", str(len(name)))
    report.check(bool(description), "frontmatter has description")
    report.check(20 <= len(description) <= 1024, "description length 20-1024", str(len(description)))

    extra = set(frontmatter) - ALLOWED_FRONTMATTER_KEYS
    report.check(not extra, "source frontmatter only has name/description", ", ".join(sorted(extra)))

    for keyword in REQUIRED_KEYWORDS:
        report.check(keyword in body, f"body contains keyword: {keyword}")

    report.check(len(body.strip().splitlines()) >= 30, "body has enough content", f"{len(body.strip().splitlines())} lines")

    missing_targets = []
    for target in relative_markdown_targets(text):
        path = root / target
        if not path.exists():
            missing_targets.append(target)
    report.check(not missing_targets, "relative references in SKILL.md exist", ", ".join(missing_targets))

    for example in ["douyin-video.md", "tool-choice.md", "content-plan.md", "meta-case.md"]:
        path = root / "examples" / example
        if not path.is_file():
            continue
        example_text = read_text(path)
        report.check("事实" in example_text, f"{example} has fact/inference section")
        report.check("待核实" in example_text, f"{example} marks unverified items")

    no_abs = []
    no_secrets = []
    for path in collect_text_files(root):
        try:
            file_text = read_text(path)
        except (UnicodeDecodeError, OSError):
            report.check(False, f"text file is UTF-8: {path.relative_to(root)}")
            continue
        if "\ufeff" in file_text:
            report.check(False, f"no BOM: {path.relative_to(root)}")
        if ABS_PATH_RE.search(file_text):
            no_abs.append(str(path.relative_to(root)))
        for pattern, label in SECRET_PATTERNS:
            if pattern in file_text:
                no_secrets.append(f"{path.relative_to(root)} ({label})")

    report.check(not no_abs, "no absolute Windows paths", ", ".join(no_abs))
    report.check(not no_secrets, "no obvious secrets", ", ".join(no_secrets))

    readme = (root / "README.md").read_text(encoding="utf-8") if (root / "README.md").is_file() else ""
    readme_targets = relative_markdown_targets(readme)
    missing_readme = [t for t in readme_targets if not (root / t).exists()]
    report.check(not missing_readme, "relative links in README exist", ", ".join(missing_readme))

    if "<owner>" in readme:
        report.info("note: README still contains <owner> placeholder; replace before publishing")
    license_path = root / "LICENSE"
    license_text = read_text(license_path) if license_path.is_file() else ""
    if "WTL" in license_text:
        report.info("note: LICENSE author is WTL; confirm before publishing")

    return report


def write_bad_repo(temp_root: Path) -> None:
    """Create a deliberately broken repo for --self-test."""
    (temp_root / "examples").mkdir(parents=True)
    (temp_root / "references").mkdir(parents=True)
    (temp_root / "docs").mkdir(parents=True)
    (temp_root / "scripts").mkdir(parents=True)
    (temp_root / "SKILL.md").write_text(
        "---\nname: bad_skill\ndescription: short\n---\n\n# bad\n",
        encoding="utf-8",
    )
    (temp_root / "README.md").write_text("# bad\n" + "sk" + "-" + "test\n", encoding="utf-8")
    (temp_root / "LICENSE").write_text("MIT\n", encoding="utf-8")
    # Intentionally omit CONTRIBUTING.md to test the missing-file check.
    for name in ["douyin-video.md", "tool-choice.md", "content-plan.md", "meta-case.md"]:
        (temp_root / "examples" / name).write_text("# bad\n", encoding="utf-8")
    (temp_root / "references" / "decision-card.md").write_text("# bad\n", encoding="utf-8")
    (temp_root / "references" / "research-playbook.md").write_text("# bad\n", encoding="utf-8")
    (temp_root / "docs" / "skillhub-listing.md").write_text("# bad\n", encoding="utf-8")
    (temp_root / "docs" / "launch-post.md").write_text("# bad\n", encoding="utf-8")
    (temp_root / "docs" / "competitive-landscape.md").write_text("# bad\n", encoding="utf-8")
    (temp_root / "docs" / "release-checklist.md").write_text("D:" + chr(92) + "secret\n", encoding="utf-8")
    (temp_root / "scripts" / "validate_skill.py").write_text("# bad\n", encoding="utf-8")
    (temp_root / "scripts" / "build_skillhub_package.py").write_text("# bad\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    if args.self_test:
        temp_root = Path(tempfile.mkdtemp(prefix="info-gap-breaker-bad-"))
        try:
            write_bad_repo(temp_root)
            report = check_repo(temp_root)
            report.print()
            if report.failed() == 0:
                print("self-test FAILED: broken repo unexpectedly passed")
                return 1
            print("self-test PASS: broken repo was rejected")
            return 0
        finally:
            shutil.rmtree(temp_root, ignore_errors=True)

    report = check_repo(Path(args.root))
    report.print()
    return 0 if report.failed() == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
