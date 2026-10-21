#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DSH skill library validator.

Usage:
    python validate_skills.py                 # validate the library this script lives in
    python validate_skills.py <dir> [...]     # validate a library root or a single skill dir

Exit codes: 0 = no FAIL; 2 = at least one FAIL; 1 = the validator itself crashed.

Design notes:
- Standard library only; runs on any machine with Python 3.8+.
- Rules are kept in sync with README.md and .schema/validation-rules.md.
- Every FAIL carries a stable code so CI and reports can cite it.
- Console strings are ASCII/English on purpose: a Windows console may use a legacy
  codepage that cannot encode Chinese, and a validator must not crash while
  reporting a problem. The documentation remains Chinese.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Set, Tuple
from urllib.parse import unquote

KEBAB_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
TITLE_RE = re.compile(r"\s+[\"']")
FENCE_RE = re.compile(r"^(```+|~~~+)")
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
EXTERNAL_PREFIXES = ("http://", "https://", "mailto:", "tel:", "data:")
SKIP_DIRS = {"__pycache__", "node_modules"}
ROOT_DOC_ALLOWLIST = {"readme.md"}
MAX_MAIN_LINES = 150


@dataclass
class Issue:
    level: str  # FAIL / WARN
    code: str
    message: str

    def render(self) -> str:
        if self.level == "WARN":
            return "       - [WARN] %s: %s" % (self.code, self.message)
        return "       - %s: %s" % (self.code, self.message)


@dataclass
class SkillResult:
    path: Path
    label: str
    name: Optional[str] = None
    references: int = 0
    issues: List[Issue] = field(default_factory=list)

    def add(self, level: str, code: str, message: str) -> None:
        self.issues.append(Issue(level, code, message))

    @property
    def has_fail(self) -> bool:
        return any(i.level == "FAIL" for i in self.issues)

    @property
    def warn_count(self) -> int:
        return sum(1 for i in self.issues if i.level == "WARN")


def harden_console() -> None:
    """Never crash while printing a path or message the console cannot encode."""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(errors="replace")  # type: ignore[attr-defined]
        except Exception:
            pass


def read_text(path: Path) -> Tuple[Optional[str], Optional[str]]:
    try:
        return path.read_text(encoding="utf-8-sig"), None
    except UnicodeDecodeError as exc:
        return None, "not valid UTF-8: %s" % exc
    except OSError as exc:
        return None, "read failed: %s" % exc


def unquote_scalar(value: str) -> str:
    value = value.strip()
    if len(value) >= 2 and value[0] == value[-1] and value[0] in ("'", '"'):
        return value[1:-1].strip()
    return value


def parse_frontmatter(text: str) -> Tuple[Optional[Dict[str, str]], Optional[str], Optional[str]]:
    """Return (fields, body, error). Only top-level scalars are parsed."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, None, "first line must be --- (YAML frontmatter start)"

    end = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end = idx
            break
    if end is None:
        return None, None, "frontmatter is not closed (missing the second ---)"

    fields: Dict[str, str] = {}
    idx = 1
    while idx < end:
        raw = lines[idx]
        stripped = raw.strip()
        if not stripped or stripped.startswith("#"):
            idx += 1
            continue
        match = re.match(r"^([A-Za-z0-9_.-]+)\s*:\s*(.*)$", raw)
        if not match:
            idx += 1  # nested map / list: unused by this library, ignore
            continue
        key, value = match.group(1), match.group(2).strip()
        if value in ("|", ">", "|-", ">-", "|+", ">+"):
            block: List[str] = []
            idx += 1
            while idx < end and (lines[idx].startswith((" ", "\t")) or not lines[idx].strip()):
                block.append(lines[idx].strip())
                idx += 1
            joiner = "\n" if value.startswith("|") else " "
            fields[key] = joiner.join(part for part in block if part).strip()
            continue
        fields[key] = unquote_scalar(value)
        idx += 1

    body = "\n".join(lines[end + 1:])
    return fields, body, None


def strip_code(text: str) -> str:
    """Remove fenced code blocks and inline code so examples are not checked as links."""
    out: List[str] = []
    in_fence = False
    fence_char = ""
    for line in text.splitlines():
        match = FENCE_RE.match(line.lstrip())
        if match:
            marker = match.group(1)[0]
            if not in_fence:
                in_fence, fence_char = True, marker
            elif marker == fence_char:
                in_fence, fence_char = False, ""
            out.append("")
            continue
        if in_fence:
            out.append("")
        else:
            out.append(INLINE_CODE_RE.sub("", line))
    return "\n".join(out)


def iter_link_targets(text: str) -> Iterable[str]:
    for match in LINK_RE.finditer(strip_code(text)):
        target = match.group(1).strip()
        if target.startswith("<") and target.endswith(">"):
            target = target[1:-1].strip()
        if TITLE_RE.search(target):
            target = TITLE_RE.split(target, 1)[0]
        yield target


def is_external(target: str) -> bool:
    lowered = target.lower()
    if lowered.startswith(EXTERNAL_PREFIXES):
        return True
    return "://" in lowered


def is_absolute(target: str) -> bool:
    return (
        target.startswith("/")
        or target.startswith("\\")
        or bool(re.match(r"^[A-Za-z]:[\\/]", target))
    )


def validate_skill(skill_dir: Path) -> SkillResult:
    result = SkillResult(path=skill_dir, label=skill_dir.name)
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        result.add("FAIL", "missing-skill-md", "no SKILL.md in this directory")
        return result

    text, error = read_text(skill_md)
    if error:
        result.add("FAIL", "link-unreadable", "SKILL.md %s" % error)
        return result
    assert text is not None

    fields, body, fm_error = parse_frontmatter(text)
    if fm_error:
        code = "frontmatter-missing" if "first line" in fm_error else "frontmatter-unclosed"
        result.add("FAIL", code, fm_error)
        return result
    assert fields is not None and body is not None

    name = fields.get("name", "").strip()
    description = fields.get("description", "").strip()
    result.name = name or None

    if not name:
        result.add("FAIL", "missing-name", "frontmatter has no name")
    elif not KEBAB_RE.match(name):
        result.add("FAIL", "bad-name", "name is not kebab-case: %r" % name)
    elif name != skill_dir.name:
        result.add("FAIL", "name-mismatch", "name=%r does not match directory %r" % (name, skill_dir.name))

    if not description:
        result.add("FAIL", "missing-description", "frontmatter has no description")
    elif not description.lower().startswith("use when"):
        result.add("WARN", "description-prefix", 'description should start with "Use when"')

    if not body.strip():
        result.add("FAIL", "empty-body", "body after frontmatter is empty")

    # Legacy camelCase invocation keys are a HARD failure in DSH: the provider
    # calls rejectLegacyInvocationKey() and throws, so the whole skill is
    # silently ignored (only a warning is logged). Checking this is essential --
    # without it the validator reports PASS for a skill DSH will never load,
    # which is exactly the "false green" this library exists to prevent.
    # Canonical keys: user-invocable, disable-model-invocation.
    for legacy in ("disableModelInvocation", "modelInvocable", "userInvocable"):
        if legacy in fields:
            result.add(
                "FAIL",
                "legacy-invocation-key",
                "frontmatter uses legacy key %r; DSH rejects it and ignores the skill "
                "(use 'user-invocable' / 'disable-model-invocation')" % legacy,
            )

    line_count = len(text.splitlines())
    if line_count > MAX_MAIN_LINES:
        result.add(
            "WARN",
            "main-too-long",
            "SKILL.md is %d lines > %d; move details to references/" % (line_count, MAX_MAIN_LINES),
        )

    markdown_files = sorted(
        p for p in skill_dir.rglob("*.md")
        if not any(part.startswith(".") for part in p.relative_to(skill_dir).parts)
    )
    ref_dir = skill_dir / "references"
    result.references = len(list(ref_dir.glob("*.md"))) if ref_dir.is_dir() else 0

    linked: Dict[Path, Set[Path]] = {}
    for md_file in markdown_files:
        md_text, md_error = read_text(md_file)
        if md_error:
            result.add("FAIL", "link-unreadable", "%s %s" % (md_file.relative_to(skill_dir), md_error))
            continue
        targets: Set[Path] = set()
        for raw_target in iter_link_targets(md_text or ""):
            target = raw_target.strip()
            if not target or target.startswith("#") or is_external(target):
                continue
            if is_absolute(target):
                result.add(
                    "WARN",
                    "link-absolute",
                    "%s uses an absolute path: %s" % (md_file.relative_to(skill_dir), target),
                )
                continue
            path_part = unquote(target.split("#", 1)[0].strip())
            if not path_part:
                continue
            resolved = (md_file.parent / path_part).resolve()
            if not resolved.exists():
                result.add(
                    "FAIL",
                    "link-broken",
                    "%s points to a missing target: %s" % (md_file.relative_to(skill_dir), target),
                )
            else:
                targets.add(resolved)
        linked[md_file.resolve()] = targets

    for ref in sorted(ref_dir.glob("*.md")) if ref_dir.is_dir() else []:
        ref_resolved = ref.resolve()
        referenced = any(
            ref_resolved in targets
            for source, targets in linked.items()
            if source != ref_resolved
        )
        if not referenced:
            result.add(
                "WARN",
                "orphan-reference",
                "%s is not linked from any Markdown in this skill" % ref.relative_to(skill_dir),
            )

    return result


def library_targets(root: Path) -> List[Path]:
    return sorted(
        p for p in root.iterdir()
        if p.is_dir() and not p.name.startswith(".") and p.name not in SKIP_DIRS
    )


def validate_root(root: Path) -> Tuple[List[SkillResult], List[Issue]]:
    results: List[SkillResult] = []
    global_issues: List[Issue] = []

    for md in sorted(root.glob("*.md")):
        if md.name.lower() not in ROOT_DOC_ALLOWLIST:
            global_issues.append(
                Issue(
                    "FAIL",
                    "flat-skill",
                    "flat skill %s at the library root; this library only accepts "
                    "directory packages, move it to <name>/SKILL.md" % md.name,
                )
            )

    dirs = library_targets(root)
    if not dirs:
        global_issues.append(Issue("WARN", "no-skills", "no skill directory found"))

    for skill_dir in dirs:
        results.append(validate_skill(skill_dir))

    seen: Dict[str, List[SkillResult]] = {}
    for result in results:
        if result.name:
            seen.setdefault(result.name, []).append(result)
    for name, group in seen.items():
        if len(group) > 1:
            labels = ", ".join(r.label for r in group)
            for result in group:
                result.add("FAIL", "duplicate-name", "name=%r appears in multiple directories: %s" % (name, labels))

    return results, global_issues


def print_report(root: Path, results: List[SkillResult], global_issues: List[Issue]) -> int:
    print("DSH skill library: %s" % root)
    for issue in global_issues:
        print("[%s] (library root)" % issue.level)
        print(issue.render())

    pass_count = 0
    fail_count = 0
    warn_count = 0
    for result in results:
        if result.has_fail:
            fail_count += 1
            header = "[FAIL]"
        else:
            pass_count += 1
            header = "[PASS]"
        if result.warn_count:
            warn_count += 1
        suffix = " (%d references)" % result.references
        print("%s %s%s" % (header, result.label, suffix))
        for issue in result.issues:
            print(issue.render())

    global_fail = any(i.level == "FAIL" for i in global_issues)
    print(
        "Summary: %d skill(s), %d pass, %d fail, %d with warnings"
        % (len(results), pass_count, fail_count, warn_count)
    )
    return 2 if (fail_count or global_fail) else 0


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate a DSH skill library: frontmatter, naming, body, internal links.",
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="library root or a single skill directory; default: the library containing this script.",
    )
    args = parser.parse_args(argv)

    targets = [Path(p).expanduser() for p in args.paths] if args.paths else [Path(__file__).resolve().parent.parent]

    worst = 0
    for target in targets:
        target = target.resolve()
        if not target.exists():
            print("DSH skill library: %s" % target)
            print("[FAIL] (library root)")
            print("       - path-missing: path does not exist")
            print("Summary: 0 skill(s), 0 pass, 1 fail, 0 with warnings")
            worst = max(worst, 2)
            continue
        if (target / "SKILL.md").is_file():
            results = [validate_skill(target)]
            global_issues: List[Issue] = []
        else:
            results, global_issues = validate_root(target)
        worst = max(worst, print_report(target, results, global_issues))
    return worst


if __name__ == "__main__":
    harden_console()
    try:
        sys.exit(main())
    except BrokenPipeError:
        sys.exit(0)
    except Exception as exc:  # validator bug, distinguishable from a validation failure
        print("VALIDATOR ERROR: %r" % exc, file=sys.stderr)
        sys.exit(1)
