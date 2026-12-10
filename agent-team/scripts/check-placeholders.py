#!/usr/bin/env python3
"""扫描目标项目的占位符（{{...}} / TODO / 待填）。模板文件 .template 跳过。"""
import re, sys
from pathlib import Path

def _harden() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


_harden()

PAT = re.compile(r"\{\{[^}]+\}\}|\bTODO\b|待填")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}
TEXT_SUFFIXES = {".md", ".markdown", ".txt", ".json", ".yaml", ".yml"}


def main(target: str) -> int:
    root = Path(target)
    if not root.is_dir():
        print(f"FAIL 目标不存在: {root}")
        return 2
    hits = []
    for p in root.rglob("*"):
        if p.is_dir() or any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.name.endswith(".template") or p.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = p.read_text(encoding="utf-8", errors="ignore")
        for no, line in enumerate(text.splitlines(), 1):
            if PAT.search(line):
                hits.append(f"{p.relative_to(root)}:{no}: {line.strip()[:80]}")
    if hits:
        print(f"FAIL 占位符 {len(hits)} 处")
        for h in hits[:50]:
            print("  " + h)
        return 2
    print("PASS 占位符 0 处")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
