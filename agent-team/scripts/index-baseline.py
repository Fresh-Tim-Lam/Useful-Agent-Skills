#!/usr/bin/env python3
"""文档索引基线：锚点=文件夹。

用法（在目标项目根执行）：
  python scripts/index-baseline.py --write    # 生成 agents/index-baseline.json
  python scripts/index-baseline.py --verify   # 校验索引与磁盘一致
  python scripts/index-baseline.py --verify --root <项目根>

判据：--verify 通过 = 文件集合与 sha256 全部一致；否则非 0 退出。
默认扫描 README.md、AGENTS.md、docs/**；可用 --roots 覆盖（逗号分隔）。
"""
import argparse
import hashlib
import json
import sys
from pathlib import Path

DEFAULT_ROOTS = ["README.md", "AGENTS.md", "docs"]
BASELINE_REL = "agents/index-baseline.json"


def _harden() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


def collect(root: Path, roots: list[str]) -> dict:
    files = {}
    for rel_root in roots:
        p = root / rel_root
        if p.is_file():
            candidates = [p]
        elif p.is_dir():
            candidates = [x for x in p.rglob("*.md") if x.is_file()]
        else:
            continue
        for f in candidates:
            rel = f.relative_to(root).as_posix()
            files[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
    return {"anchor": "folder", "roots": roots, "files": files}


def main() -> int:
    _harden()
    parser = argparse.ArgumentParser(description="文档索引基线（锚点=文件夹）")
    parser.add_argument("--write", action="store_true", help="写基线")
    parser.add_argument("--verify", action="store_true", help="校验基线")
    parser.add_argument("--root", default=".", help="项目根（默认当前目录）")
    parser.add_argument("--roots", default=",".join(DEFAULT_ROOTS), help="扫描根，逗号分隔")
    args = parser.parse_args()
    if not (args.write or args.verify):
        print("usage: python scripts/index-baseline.py --write|--verify [--root .] [--roots README.md,AGENTS.md,docs]")
        return 2
    root = Path(args.root).resolve()
    roots = [r.strip() for r in args.roots.split(",") if r.strip()]
    current = collect(root, roots)
    if not current["files"]:
        print("FAIL 索引为空（扫描根都不存在）")
        return 2
    baseline = root / BASELINE_REL
    if args.write:
        baseline.parent.mkdir(parents=True, exist_ok=True)
        baseline.write_text(json.dumps(current, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(f"WROTE {BASELINE_REL} files={len(current['files'])}")
        return 0
    if not baseline.is_file():
        print(f"FAIL 缺基线: {BASELINE_REL}（先 --write）")
        return 2
    saved = json.loads(baseline.read_text(encoding="utf-8"))
    old, new = saved.get("files", {}), current["files"]
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    changed = sorted(k for k in set(old) & set(new) if old[k] != new[k])
    if added or removed or changed:
        print(f"FAIL 索引漂移: added={len(added)} removed={len(removed)} changed={len(changed)}")
        for k in added[:20]:
            print(f"  + {k}")
        for k in removed[:20]:
            print(f"  - {k}")
        for k in changed[:20]:
            print(f"  ~ {k}")
        return 2
    print(f"PASS 索引一致（anchor=folder, files={len(new)}）")
    return 0


if __name__ == "__main__":
    sys.exit(main())
