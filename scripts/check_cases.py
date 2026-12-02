#!/usr/bin/env python3
"""Structural checks for the decision-card examples.

This is not a semantic fact-checker. It only verifies that each example has the
required decision-card sections and that the comparison table is complete.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CASE_FILES = [
    "examples/douyin-video.md",
    "examples/tool-choice.md",
    "examples/content-plan.md",
    "examples/meta-case.md",
]

REQUIRED_HEADINGS = [
    "你的真实目标",
    "你原来的方案",
    "别人怎么做",
    "你可能不知道的选项",
    "路径对比",
    "建议 + 什么情况下不建议",
    "需要你拍板的一个问题",
    "事实 / 推断 / 待核实",
]


def check_case(path: Path) -> list[str]:
    problems: list[str] = []
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    for heading in REQUIRED_HEADINGS:
        if f"### {heading}" not in text and f"## {heading}" not in text:
            problems.append(f"missing section: {heading}")

    table_lines = [line for line in text.splitlines() if line.strip().startswith("|")]
    data_rows = [
        line
        for line in table_lines
        if line.strip().startswith("|")
        and not re.fullmatch(r"\|[\s:|-]+\|", line.strip())
        and "路径" not in line
        and "---" not in line
    ]
    if len(data_rows) < 3:
        problems.append(f"comparison table needs at least 3 paths, found {len(data_rows)}")

    if "待核实" not in text:
        problems.append("missing 待核实 marker")
    if "事实" not in text:
        problems.append("missing 事实 marker")
    if "来源" not in text:
        problems.append("missing 来源 marker")
    if "拍板" not in text:
        problems.append("missing 拍板 marker")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    args = parser.parse_args()
    root = Path(args.root)

    failed = 0
    for name in CASE_FILES:
        path = root / name
        if not path.is_file():
            print(f"FAIL  {name}: file missing")
            failed += 1
            continue
        problems = check_case(path)
        if problems:
            failed += 1
            print(f"FAIL  {name}")
            for problem in problems:
                print(f"  - {problem}")
        else:
            print(f"PASS  {name}")

    print()
    print(f"summary: {len(CASE_FILES) - failed} passed, {failed} failed")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
