#!/usr/bin/env python3
"""校验 agents/init-state.json：版本、项目、五阶段、状态枚举、gate、signoff、独立验收。

signoff（可选，默认 pending）：
  {"status": "pending|human|delegated", "by": "...", "at": "..."}
- status 必须为三值之一；human/delegated 时 by 与 at 不能为空。
- delegated 仅在用户明确授权时合法（机器只能校验 by/at 存在，授权本身由 init-report 披露）。
- 阶段 4（accept-handoff）为 done 时，signoff 必须为 human 或 delegated；pending/缺失即 FAIL。

verification（阶段 4 done 时必需）：
  {"mode":"independent|self-audit","writer_roles":[...],"writer_sessions":[...],
   "verifier_role":"verifier","verifier_session":"...","self_audit_reason":""}
- independent：verifier_session 不能为空，且不能出现在 writer_sessions 中；verifier_role 不能在 writer_roles 中。
- self-audit：必须写 self_audit_reason；报告必须披露不是独立验收。
"""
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
SIGNOFF = {"pending", "human", "delegated"}
VERIFY_MODES = {"independent", "self-audit"}


def _check_verification(data: dict, fails: list[str]) -> None:
    v = data.get("verification")
    if not isinstance(v, dict):
        fails.append("缺 verification（阶段 4 需要独立验收或 self-audit 说明）")
        return
    mode = v.get("mode")
    if mode not in VERIFY_MODES:
        fails.append(f"verification.mode 非法: {mode}")
    writer_roles = v.get("writer_roles")
    writer_sessions = v.get("writer_sessions")
    verifier_role = v.get("verifier_role")
    verifier_session = v.get("verifier_session")
    if not isinstance(writer_roles, list) or not all(isinstance(x, str) for x in writer_roles):
        fails.append("verification.writer_roles 必须为字符串数组")
    if not isinstance(writer_sessions, list) or not all(isinstance(x, str) for x in writer_sessions):
        fails.append("verification.writer_sessions 必须为字符串数组")
    if not str(verifier_role or "").strip():
        fails.append("verification.verifier_role 不能为空")
    if not str(verifier_session or "").strip():
        fails.append("verification.verifier_session 不能为空")
    if mode == "independent":
        if isinstance(writer_sessions, list) and verifier_session in writer_sessions:
            fails.append("verification.verifier_session 不能与 writer_sessions 相同（独立验收失败）")
        if isinstance(writer_roles, list) and verifier_role in writer_roles:
            fails.append("verification.verifier_role 不能与 writer_roles 相同（独立验收失败）")
    elif mode == "self-audit":
        if not str(v.get("self_audit_reason") or "").strip():
            fails.append("verification.mode=self-audit 时必须写 self_audit_reason")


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

    signoff = data.get("signoff")
    so_status = "pending"
    if signoff is not None:
        if not isinstance(signoff, dict):
            fails.append("signoff 必须为对象")
        else:
            so_status = signoff.get("status", "pending")
            if so_status not in SIGNOFF:
                fails.append(f"signoff.status 非法: {so_status}")
            if so_status in ("human", "delegated"):
                for key in ("by", "at"):
                    if not str(signoff.get(key) or "").strip():
                        fails.append(f"signoff.{key} 不能为空（status={so_status}）")
            if so_status == "pending":
                for key in ("by", "at"):
                    if str(signoff.get(key) or "").strip():
                        fails.append(f"signoff.{key} 应留空（status=pending）")

    if isinstance(stages, list) and len(stages) == 5:
        stage4_status = stages[4].get("status")
        if stage4_status == "done" and so_status not in ("human", "delegated"):
            fails.append("阶段 4 done 但 signoff 未 human/delegated（无人类时保持 blocked/pending，不得伪造）")
        if stage4_status == "done":
            _check_verification(data, fails)

    if fails:
        print(f"FAIL {len(fails)} 项")
        for f in fails:
            print("  " + f)
        return 2
    print(f"PASS init-state 合法（signoff={so_status}）")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) > 1 else "agents/init-state.json"))
