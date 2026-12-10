#!/usr/bin/env python3
"""校验 agents/init-state.json：版本、项目、五阶段、状态枚举、gate。"""
import json, sys
from pathlib import Path

def _harden() -> None:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass


_harden()

STAGES = ["assess-plan", "project-docs", "team-org", "index-tools", "accept-handoff"]
STATUS = {"pending", "in_progress", "blocked", "done", "skipped"}


def main(path: str) -> int:
    p = Path(path)
    if not p.is_file():
        print(f"FAIL 文件不存在: {p}")
        return 2
    try:
        data = json.loads(p.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        print(f"FAIL JSON 解析失败: {exc}")
        return 2
    fails = []
    if data.get("campaign_version") != 1:
        fails.append("campaign_version 必须为 1")
    if not data.get("project"):
        fails.append("缺 project")
    stages = data.get("stages")
    if not isinstance(stages, list) or len(stages) != 5:
        fails.append("stages 必须为 5 个")
    else:
        for i, st in enumerate(stages):
            if st.get("id") != i:
                fails.append(f"阶段 {i} id 不匹配")
            if st.get("name") != STAGES[i]:
                fails.append(f"阶段 {i} name 应为 {STAGES[i]}")
            if st.get("status") not in STATUS:
                fails.append(f"阶段 {i} status 非法: {st.get('status')}")
            if not isinstance(st.get("gate"), dict):
                fails.append(f"阶段 {i} 缺 gate")
    if not isinstance(data.get("blockers"), list):
        fails.append("blockers 必须为数组")
    if fails:
        print(f"FAIL {len(fails)} 项")
        for f in fails:
            print("  " + f)
        return 2
    print("PASS init-state 合法")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "agents/init-state.json"))
