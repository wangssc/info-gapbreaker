#!/usr/bin/env python3
"""Build a SkillHub / WorkBuddy ready package for info-gap-breaker.

Only uses the Python standard library.

Usage:
    python scripts/build_skillhub_package.py
    python scripts/build_skillhub_package.py --root /path/to/repo

Output:
    dist/info-gap-breaker/SKILL.md
    dist/info-gap-breaker/references/*
    dist/info-gap-breaker/examples/*
    dist/info-gap-breaker.zip
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

PACKAGE_NAME = "info-gap-breaker"
VERSION = "1.0.0"
AUTHOR = "WTL"
DISPLAY_NAME = "信息差破壁"
SUMMARY = "用户提出想法时，先查现成做法与更优解，再给 2–3 条路径和一张决策卡，由用户拍板。"
DESCRIPTION_ZH = (
    "信息差破壁不直接照做。它先把你的真实目标和候选方案拆开，再做四差扫描"
    "（存在差 / 方案差 / 成本差 / 可达差），比较 2–3 条路径的条件、成本、风险、"
    "维护和可逆性，最后给你一张能拍板的决策卡。"
)
DESCRIPTION_EN = (
    "Info Gap Breaker is a skill for people who ask AI to \"do X with tool Y\" — "
    "when Y is just one option, not the answer. Before executing, it separates the real goal "
    "from the method, scans existing solutions and better alternatives, and outputs a decision "
    "card with 2–3 paths. You pick the path; only then does it act."
)
EXAMPLES_ZH = [
    "用浏览器自动化脚本抓抖音视频做对标拆解",
    "50 元内办公鼠标",
    "做一期 AI 科普视频",
    "把这个技能自己做出来",
]
REQUIRED_ZIP_ENTRIES = [
    f"{PACKAGE_NAME}/SKILL.md",
    f"{PACKAGE_NAME}/references/decision-card.md",
    f"{PACKAGE_NAME}/references/research-playbook.md",
    f"{PACKAGE_NAME}/examples/meta-case.md",
]
ABS_PATH_RE = re.compile(r"(?<![A-Za-z0-9])[A-Za-z]:[\\/]")


def write_text(path: Path, text: str) -> None:
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


def read_text(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    if text.startswith("\ufeff"):
        text = text[1:]
    return text


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    lines = text.replace("\r\n", "\n").split("\n")
    if not lines or lines[0].strip() != "---":
        raise ValueError("SKILL.md is missing opening frontmatter delimiter")
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        raise ValueError("SKILL.md is missing closing frontmatter delimiter")
    data: dict[str, str] = {}
    current_key = None
    for line in lines[1:end]:
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        if line[:1].isspace() and current_key:
            data[current_key] += " " + line.strip()
            continue
        if ":" not in line:
            raise ValueError(f"invalid frontmatter line: {line!r}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            value = value[1:-1]
        data[key] = value
        current_key = key
    return data, "\n".join(lines[end + 1 :]).lstrip("\n")


def yaml_scalar(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def build_frontmatter(source: dict[str, str]) -> str:
    name = source.get("name", PACKAGE_NAME)
    description = source.get("description", "")
    lines = [
        "---",
        f"name: {yaml_scalar(name)}",
        f"description: {yaml_scalar(description)}",
        f"display_name: {yaml_scalar(DISPLAY_NAME)}",
        f"displayName: {yaml_scalar(DISPLAY_NAME)}",
        f"slug: {yaml_scalar(PACKAGE_NAME)}",
        f"version: {yaml_scalar(VERSION)}",
        f"author: {yaml_scalar(AUTHOR)}",
        f"license: {yaml_scalar('MIT')}",
        f"summary: {yaml_scalar(SUMMARY)}",
        f"description_zh: {yaml_scalar(DESCRIPTION_ZH)}",
        f"description_en: {yaml_scalar(DESCRIPTION_EN)}",
        "examples_zh:",
    ]
    for example in EXAMPLES_ZH:
        lines.append(f"  - {yaml_scalar(example)}")
    lines.append("---")
    return "\n".join(lines)


def copy_tree(source: Path, target: Path) -> None:
    if not source.is_dir():
        raise FileNotFoundError(f"missing directory: {source}")
    for path in source.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(source)
        destination = target / relative
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)


def check_text_files(package_dir: Path) -> list[str]:
    problems: list[str] = []
    for path in package_dir.rglob("*"):
        if not path.is_file() or path.suffix.lower() not in {".md", ".txt", ".py", ".yml", ".json"}:
            continue
        try:
            text = read_text(path)
        except (UnicodeDecodeError, OSError) as exc:
            problems.append(f"{path.relative_to(package_dir)}: not UTF-8 ({exc})")
            continue
        if ABS_PATH_RE.search(text):
            problems.append(f"{path.relative_to(package_dir)}: contains absolute Windows path")
    return problems


def build(root: Path) -> int:
    source_skill = root / "SKILL.md"
    if not source_skill.is_file():
        print(f"FAIL  missing {source_skill}")
        return 1

    source_text = read_text(source_skill)
    source_frontmatter, body = split_frontmatter(source_text)
    if not source_frontmatter.get("name"):
        print("FAIL  SKILL.md frontmatter is missing name")
        return 1
    if not source_frontmatter.get("description"):
        print("FAIL  SKILL.md frontmatter is missing description")
        return 1

    dist = root / "dist"
    package_dir = dist / PACKAGE_NAME
    zip_path = dist / f"{PACKAGE_NAME}.zip"

    if dist.exists():
        shutil.rmtree(dist)
    package_dir.mkdir(parents=True, exist_ok=True)

    package_skill = build_frontmatter(source_frontmatter) + "\n\n" + body
    write_text(package_dir / "SKILL.md", package_skill)

    for directory in ["references", "examples"]:
        copy_tree(root / directory, package_dir / directory)

    for name in ["README.md", "LICENSE", "CONTRIBUTING.md"]:
        source = root / name
        if source.is_file():
            shutil.copy2(source, package_dir / name)

    problems = check_text_files(package_dir)
    if problems:
        print("FAIL  package contains problems:")
        for problem in problems:
            print("  - " + problem)
        return 1

    with zipfile.ZipFile(zip_path, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in sorted(package_dir.rglob("*")):
            if path.is_file():
                archive.write(path, path.relative_to(dist).as_posix())

    with zipfile.ZipFile(zip_path, "r") as archive:
        names = set(archive.namelist())
        missing = [entry for entry in REQUIRED_ZIP_ENTRIES if entry not in names]
        count = len([name for name in names if not name.endswith("/")])
        if missing:
            print("FAIL  zip is missing required entries:")
            for entry in missing:
                print("  - " + entry)
            return 1
        if count <= 3:
            print(f"FAIL  zip has too few files: {count}")
            return 1
        bad = archive.testzip()
        if bad:
            print(f"FAIL  zip is corrupted at: {bad}")
            return 1

    print("PASS  package built")
    print(f"  folder: {package_dir.relative_to(root).as_posix()}")
    print(f"  zip:    {zip_path.relative_to(root).as_posix()}")
    print(f"  files:  {count}")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    return build(Path(args.root))


if __name__ == "__main__":
    sys.exit(main())
