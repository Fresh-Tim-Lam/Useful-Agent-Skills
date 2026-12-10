#!/usr/bin/env python3
"""最终态文档检查器：阶段 4 才跑。

阶段 1–3 用 check-placeholders.py；本脚本检查：
- 必需文档存在（含 init-report 等最终态文件）
- 每个目录有 README（跳过 agents/roles/**、agents/members/**）
- Markdown 相对链接可解析
"""
import re, sys
from pathlib import Path


def _harden() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


_harden()

REQUIRED = [
    "README.md", "AGENTS.md", "docs/README.md",
    "agents/org.json", "agents/routing.md",
    "agents/init-state.json", "agents/init-report.md",
]
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def main(target: str) -> int:
    root = Path(target)
    if not root.is_dir():
        print(f"FAIL 目标不存在: {root}")
        return 2
    fails = []
    for rel in REQUIRED:
        if not (root / rel).is_file():
            fails.append(f"缺文件: {rel}")
    for d in root.rglob("*"):
        if not d.is_dir() or any(p in SKIP_DIRS for p in d.parts):
            continue
        rel = d.relative_to(root)
        # 角色/成员目录由 ROLE.md / WORKSPACE.md 自带规范，不要求目录 README
        if rel.parts[:1] == ("agents",) and len(rel.parts) >= 2 and rel.parts[1] in ("roles", "members"):
            continue
        if not (d / "README.md").is_file():
            fails.append(f"目录缺 README: {rel}/")
    for md in root.rglob("*.md"):
        if any(p in SKIP_DIRS for p in md.parts):
            continue
        for raw in LINK.findall(md.read_text(encoding="utf-8", errors="ignore")):
            t = raw.strip()
            if not t or t.startswith(("#", "http://", "https://", "mailto:", "data:")):
                continue
            dest = (md.parent / t.split("#")[0]).resolve()
            if not dest.exists():
                fails.append(f"断链: {md.relative_to(root)} -> {t}")
    if fails:
        print(f"FAIL {len(fails)} 项")
        for f in fails[:50]:
            print("  " + f)
        return 2
    print("PASS 文档齐全、目录 README 齐、链接全通（最终态）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "."))
