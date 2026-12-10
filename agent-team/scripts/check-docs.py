#!/usr/bin/env python3
"""文档检查器（分阶段）。

默认：最终态基础文档 + 每目录 README + Markdown 链接；**不要求** agents/init-report.md。
--with-report（别名 --final）：额外要求 agents/init-report.md，供阶段 4 写完报告后跑。
阶段 1–3 用 check-placeholders.py；本脚本的目录 README 与链接检查不依赖报告是否存在。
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

REQUIRED_BASE = [
    "README.md", "AGENTS.md", "docs/README.md",
    "agents/org.json", "agents/routing.md",
    "agents/init-state.json",
]
REPORT_REL = "agents/init-report.md"
LINK = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
SKIP_DIRS = {".git", "node_modules", "__pycache__"}


def main(target: str, with_report: bool = False) -> int:
    root = Path(target)
    if not root.is_dir():
        print(f"FAIL 目标不存在: {root}")
        return 2
    fails = []
    required = REQUIRED_BASE + ([REPORT_REL] if with_report else [])
    for rel in required:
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
                # 报告未写时允许文档索引先链接 agents/init-report.md（阶段 4 前不报断链）
                if (not with_report) and dest == (root / REPORT_REL).resolve():
                    continue
                fails.append(f"断链: {md.relative_to(root)} -> {t}")
    if fails:
        print(f"FAIL {len(fails)} 项")
        for f in fails[:50]:
            print("  " + f)
        return 2
    mode = "含 init-report" if with_report else "基础（不要求 init-report）"
    print(f"PASS 文档齐全、目录 README 齐、链接全通（{mode}）")
    return 0


if __name__ == "__main__":
    _args = [a for a in sys.argv[1:] if not a.startswith("--")]
    _with_report = ("--with-report" in sys.argv) or ("--final" in sys.argv)
    sys.exit(main(_args[0] if _args else ".", _with_report))
