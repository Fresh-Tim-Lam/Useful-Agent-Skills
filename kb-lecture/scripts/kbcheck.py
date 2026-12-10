#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
kbcheck.py — 课堂体知识库条目检查器

只验"引用完整性 / 状态一致性 / schema 合法性"，不验内容对错。

用法:
    python3 kbcheck.py <目录> [--json] [--stale]

文件头两种：.md 用 --- yaml --- 或 ```yaml 块；.html 用 <!--kb ... -->

E（退出码 1）:
    schema 缺字段 / kind 非法 / mastery 越界 / strength 非法
    id 重复 / statement 完全重复
    statement 与标题、⑥ 复现不一致
    依赖成环
    强度越级（assumes/measures 封顶）
    边类型非法
    strength=E 却无证据表；strength=S 却无出处
    引用已废弃（deprecated / superseded）的条目
    alias_of / superseded_by / contradicts 指向不存在的 id
    正文「依据 X」未在 ② 声明
    禁语命中
W（仅提示）:
    depends_on 悬空
    statement 疑似重复（相似度 ≥ 0.85）
    六节不全 / id 不规范
--stale 额外列出: 久未验证、statement 超长、mastery 低却被反复引用

退出码: 有 E 则 1，否则 0。
"""

import re
import sys
import json
import datetime
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None


def _harden_console():
    """避免 Windows 非 UTF-8 控制台/重定向（如 cp1252）把中文输出打成 UnicodeEncodeError。

    标准输出被重定向时 Windows 的 sys.stdout.encoding 常是 cp1252，打印中文会抛异常，
    校验结果本身反而丢失。能切 UTF-8 就切，切不动至少把编码错误降级为替换字符；
    不改校验逻辑与退出码语义。
    """
    for stream in (sys.stdout, sys.stderr):
        try:
            enc = (getattr(stream, "encoding", "") or "").lower().replace("-", "").replace("_", "")
            if enc == "utf8":
                continue
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            try:
                stream.reconfigure(errors="replace")
            except Exception:
                pass


REQUIRED = ["id", "statement", "formal", "kind", "mastery",
            "depends_on", "applies_when", "fails_when"]
KINDS = {"定义", "引理", "定理", "例", "反例", "陷阱", "观察", "规范"}
STRENGTHS = {"T", "E", "H", "S"}
RANK = {"T": 3, "S": 3, "E": 2, "H": 1}
EDGE_KINDS = {"proves", "assumes", "measures"}
SECTIONS = ["① 用途与触发", "② 前提", "③ 符号表", "④", "⑤ 边界与失效", "⑥ 回到命题"]

# 四族骨架：不同知识形态不同讲法（见 references/skeletons.md）
# 讲法（mode）与骨架 1:1。kind 只作 id 类型码与缺省兜底，不再决定讲法。
KIND_TO_MODE = {"定义": "M3", "引理": "M1", "定理": "M1", "例": "M5",
                "反例": "M5", "陷阱": "M6", "观察": "M6", "规范": "M2"}
LEGACY_FRAME = {"演绎": "M1", "契约": "M2", "判据": "M3", "权衡": "M6",
                "例证": "M5", "流程": "M4"}
MODES = {"M1": "演算", "M2": "溯源", "M3": "划界", "M4": "流程",
         "M5": "实例", "M6": "取舍"}
MODE_SECS = {
    "M2": ["①", "②", "③", "④", "⑤", "⑥"],
    "M3": ["①", "②", "③", "④", "⑤", "⑥"],
    "M4": ["①", "②", "③", "④", "⑤", "⑥"],
    "M5": ["①", "②", "③", "④", "⑤"],
    "M6": ["①", "②", "③", "④", "⑤", "⑥"],
}
MODE_BANNED = {
    "M2": ["按惯例", "大多数实现", "业界标准", "一般都这样", "约定俗成"],
    "M3": ["顾名思义", "基本上算", "大致就是", "显然属于"],
    "M4": ["大同小异", "详见", "不再赘述"],
    "M5": ["无需多言"],
    "M6": ["更先进", "主流选择", "性能更优", "更好的方案"],
}
# 非演绎族只查编号节位存在 + 族内关键词
FRAMES = {"演绎", "契约", "判据", "权衡", "例证"}
FAM_SECS = {"契约": ["①", "②", "③", "④", "会错在"],
            "判据": ["①", "②", "③", "④"],
            "权衡": ["①", "②", "③"],
            "例证": ["①", "②", "③"]}
FAM_BANNED = {
    "契约": ["一般都这样", "按惯例", "大多数实现", "约定俗成", "业界标准"],
    "判据": ["顾名思义", "显然属于", "基本上算", "大致就是"],
    "权衡": ["更先进", "主流选择", "性能更优", "更好的方案"],
    "例证": ["显然", "易证", "可以证明", "由对称性"],
}
BANNED = [
    (r"易证", "易证"), (r"显然", "显然"), (r"直接得", "直接得"), (r"即得", "即得"),
    (r"由对称性", "由对称性"), (r"可以证明", "可以证明"), (r"知道就行", "知道就行"),
    (r"(?:^|[，。；、\s（(])略(?:$|[，。；、\s）)。])", "略"),
]
ID_RE = re.compile(r"^(?:[a-z]{2,4}\.)?(?:\d+(?:\.\d+)*[-.]?)?[DLTEXPON]\d+$")
STALE_DAYS = 90
MAX_STMT = 120

issues, entries = [], {}   # id -> meta（含 _deps/_body/_file/_strength/_status）


def add(level, eid, msg):
    issues.append({"level": level, "id": eid, "msg": msg})


def load(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    yaml_txt, body = None, text
    if path.suffix == ".md":
        m = re.match(r"^---\n(.*?)\n---\n?", text, re.S)
        if m:
            yaml_txt, body = m.group(1), text[m.end():]
        else:
            m = re.match(r"^```ya?ml\n(.*?)\n```\n?", text, re.S)
            if m:
                yaml_txt, body = m.group(1), text[m.end():]
    else:
        m = re.search(r"<!--\s*kb\s*(.*?)-->", text, re.S)
        if m:
            yaml_txt, body = m.group(1), text[m.end():]
    return yaml_txt, body


def norm_deps(raw):
    out = []
    for d in raw or []:
        if isinstance(d, str):
            out.append((d.strip(), "proves"))
        elif isinstance(d, dict) and d.get("id"):
            out.append((str(d["id"]).strip(), str(d.get("kind") or "proves")))
    return out


def parse_status(st):
    """返回 (kind, target)；kind ∈ active/deprecated/alias/superseded"""
    st = str(st or "active").strip()
    for p, k in (("alias_of:", "alias"), ("superseded_by:", "superseded")):
        if st.startswith(p):
            return k, st[len(p):].strip()
    return ("deprecated", None) if st == "deprecated" else ("active", None)


def load_one(path: Path):
    yaml_txt, body = load(path)
    if not yaml_txt:
        add("E", path.stem, "没有 yaml 头（.md 用 --- 包裹；.html 用 <!--kb ... -->）")
        return
    if yaml is None:
        add("E", path.stem, "缺少 PyYAML，无法解析")
        return
    try:
        meta = yaml.safe_load(yaml_txt) or {}
    except Exception as e:
        add("E", path.stem, f"yaml 解析失败: {e}")
        return

    eid = str(meta.get("id") or path.stem)
    meta["_deps"] = norm_deps(meta.get("depends_on"))
    meta["_body"] = body
    meta["_file"] = str(path)
    meta["_status"] = parse_status(meta.get("status"))
    if eid in entries:
        add("E", eid, f"id 重复：{entries[eid]['_file']} 与 {path}")
    else:
        entries[eid] = meta


def _n(s):
    return re.sub(r"^[\s*>]+|[\s*。．.！!？?]+$", "", s).strip()


def _sig(s):
    """去掉标点与空白，用于重复判定"""
    return re.sub(r"[\s，。、；：！？,.;:!?（）()【】\[\]“”\"'`*_$\\-]+", "", s or "")


def _bigrams(s):
    return {s[i:i + 2] for i in range(len(s) - 1)} if len(s) > 1 else {s}


def sim(a, b):
    A, B = _bigrams(a), _bigrams(b)
    return len(A & B) / len(A | B) if (A | B) else 0.0


def check_schema(eid, meta, body):
    for k in REQUIRED:
        if k not in meta or meta[k] in (None, ""):
            # 契约/判据族常无式子：formal 与 source 二者必居其一
            if k == "formal" and meta.get("source"):
                continue
            add("E", eid, f"缺字段 {k}" + ("（也可用 source 顶替）" if k == "formal" else ""))

    kind = meta.get("kind")
    if kind not in KINDS:
        add("E", eid, f"kind 非法: {kind}（应为 {'/'.join(sorted(KINDS))}）")

    m = meta.get("mastery")
    if not isinstance(m, int) or not (1 <= m <= 4):
        add("E", eid, f"mastery 越界: {m}（应为 1–4 整数）")

    st = meta.get("strength")
    if st is None:
        st = {"观察": "E", "规范": "S", "陷阱": "H"}.get(kind, "T")
    if st not in STRENGTHS:
        add("E", eid, f"strength 非法: {st}（应为 T/E/H/S）")
        st = "T"
    meta["_strength"] = st

    # 生命周期
    skind, starget = meta["_status"]
    raw = str(meta.get("status") or "active")
    if raw != "active" and raw != "deprecated" and not raw.startswith(
            ("alias_of:", "superseded_by:")):
        add("E", eid, f"status 非法: {raw}（active / deprecated / alias_of:<id> / superseded_by:<id>）")
    if skind in ("alias", "superseded") and not starget:
        add("E", eid, f"status 缺目标 id: {raw}")
    if skind == "alias":
        return  # 别名条目只是个指针，不检查正文

    if not ID_RE.match(eid):
        add("W", eid, "id 不符合命名规范 <章>.<节>-<类型码><序号>")

    stmt = _n(str(meta.get("statement") or ""))
    # .html 里命题后面会跟 </b></div> 之类，先剥标签再比
    flat = re.sub(r"<[^>]+>", "", body)
    norm = {_n(o) for o in re.findall(r"【" + re.escape(eid) + r"】([^\n<]*)", flat)}
    norm.discard("")
    if not norm:
        add("W", eid, f"正文找不到【{eid}】命题复现（标题与 ⑥ 至少各出现一次）")
    if len(norm) > 1:
        add("E", eid, f"命题复现不一致，出现 {len(norm)} 种写法: " +
            " | ".join(sorted(norm)[:3]))
    elif norm and stmt and list(norm)[0] != stmt:
        add("E", eid, f"标题/⑥ 与 statement 不一致: 「{list(norm)[0][:30]}…」")

    mode = str(meta.get("mode") or "").strip().upper()
    frame = meta.get("frame")
    if mode and mode not in MODES:
        add("E", eid, f"mode 非法: {meta.get('mode')}（应为 M1–M6：{'/'.join(f'{k} {v}' for k, v in MODES.items())}）")
        mode = ""
    if not mode and frame:
        mode = LEGACY_FRAME.get(frame, "")
        if not mode:
            add("E", eid, f"frame 非法: {frame}（旧字段，可用值 {sorted(LEGACY_FRAME)}；建议改写成 mode）")
    if not mode:
        mode = KIND_TO_MODE.get(meta.get("kind"), "M1")
    mname = MODES.get(mode, mode)
    if mode == "M1":
        # M1 演算：锁死六节，一字不改
        for s in SECTIONS:
            if s not in body:
                add("W", eid, f"[M1 演算·锁死] 缺小节 {s}")
        for pat, name in BANNED:
            if re.search(pat, body):
                add("E", eid, f"[M1] 禁语命中「{name}」")
    else:
        for s in MODE_SECS.get(mode, []):
            if s not in body:
                add("W", eid, f"[{mode} {mname}] 缺小节位 {s}")
        for w in MODE_BANNED.get(mode, []):
            if w in body:
                add("E", eid, f"[{mode} {mname}] 禁语命中「{w}」——这是本讲法的糊弄话")

    declared = set()
    sec2 = re.search(r"② 前提(.*?)(?:③ 符号表|$)", body, re.S)
    if sec2:
        declared.update(re.findall(r"^\|\s*([A-Za-z]\d+)\s*\|", sec2.group(1), re.M))
    for u in sorted(set(re.findall(r"依据\s*([A-Za-z]\d+)", body)) - declared):
        add("E", eid, f"正文「依据 {u}」未在 ② 前提声明")

    sec4 = re.search(r"### ④(.*?)(?:### ⑤|$)", body, re.S)
    s4 = sec4.group(1) if sec4 else ""
    if st == "E":
        need = ["数据集", "基线", "指标", "幅度", "样本量", "复现条件"]
        got = [k for k in need if k in s4]
        if len(got) < 4:
            add("E", eid, f"strength=E 但 ④ 证据表只命中 {len(got)}/6 列 {got}（至少 4 列）")
        if not re.search(r"\d", s4):
            add("E", eid, "strength=E 但 ④ 无任何数值——证据必须有数")
    if st == "S":
        if not (meta.get("source") or re.search(r"版本|RFC|IETF|规范|文档", body)):
            add("E", eid, "strength=S 但无出处/版本（补 source 或 ④ 写 RFC/文档版本）")
        elif not re.search(r"RFC\s*\d+|802\.\d+[a-z]*|\d+\.\d+版|v\d+\.\d+|GB/T\s*\d+|ISO\s*\d+", body + str(meta.get("source", ""))):
            add("W", eid, "strength=S 但未见可核对的编号/版本号——「文档」二字不算出处")
    if st == "H":
        if "无量化证据" not in body and not meta.get("source"):
            add("W", eid, "strength=H 但既无「无量化证据」声明也无 source——H 要诚实标注")

    for did, _ in meta["_deps"]:
        if did not in entries and "⚠️" not in body:
            add("W", eid, f"依赖 {did} 悬空，但正文未出现 ⚠️ 标记")


def resolve(did, alias):
    seen = set()
    while did in alias and did not in seen:
        seen.add(did)
        did = alias[did]
    return did


def check_second_pass():
    alias = {}
    for eid, meta in entries.items():
        k, t = meta["_status"]
        if k == "alias" and t:
            alias[eid] = t

    referenced = {}
    for eid, meta in entries.items():
        if meta["_status"][0] == "alias":
            continue
        for did, kind in meta["_deps"]:
            referenced[did] = referenced.get(did, 0) + 1
            if kind not in EDGE_KINDS:
                add("E", eid, f"边类型非法: {kind}（应为 proves/assumes/measures）")
                continue
            tgt = resolve(did, alias)
            dep = entries.get(tgt)
            if not dep:
                continue
            tk = dep["_status"][0]
            if tk in ("deprecated", "superseded"):
                alt = dep["_status"][1] or ""
                add("E", eid, f"引用了已{'废弃' if tk == 'deprecated' else '被取代'}"
                              f"的条目 {tgt}（应改引 {alt or '替代条目'}）")
            if kind != "proves":
                if RANK.get(meta["_strength"], 3) > RANK.get(dep.get("_strength"), 3):
                    add("E", eid, f"强度越级：本条 {meta['_strength']} 通过 {kind} "
                                  f"挂在 {tgt}（{dep.get('_strength')}）上")

    for eid, meta in entries.items():
        k, t = meta["_status"]
        if k in ("alias", "superseded") and t and resolve(t, alias) not in entries:
            add("E", eid, f"{k} 目标不存在: {t}")

    for eid, meta in entries.items():
        for c in (meta.get("contradicts") or []):
            c = str(c).strip()
            if resolve(c, alias) not in entries:
                add("E", eid, f"contradicts 指向不存在的条目: {c}")

    # 重复检测（跳过 alias 条目）
    live = [(e, m) for e, m in entries.items() if m["_status"][0] != "alias"]
    for i in range(len(live)):
        for j in range(i + 1, len(live)):
            a_id, a = live[i]
            b_id, b = live[j]
            sa, sb = _sig(str(a.get("statement"))), _sig(str(b.get("statement")))
            if not sa or not sb:
                continue
            if sa == sb:
                add("E", a_id, f"statement 与 {b_id} 完全重复（应合并或建 alias）")
            elif sim(sa, sb) >= 0.85:
                add("W", a_id, f"statement 与 {b_id} 疑似重复（相似度 {sim(sa, sb):.2f}）")

    color = {}

    def dfs(u, stack):
        color[u] = 1
        for v, _ in entries.get(u, {}).get("_deps", []):
            v = resolve(v, alias)
            if v not in entries:
                continue
            if color.get(v) == 1:
                cyc = stack[stack.index(v):] + [v] if v in stack else [u, v]
                add("E", u, "依赖成环: " + " → ".join(cyc))
            elif color.get(v, 0) == 0:
                dfs(v, stack + [v])
        color[u] = 2

    for eid in list(entries):
        if color.get(eid, 0) == 0:
            dfs(eid, [eid])
    return referenced, alias


def stale_report(referenced):
    today = datetime.date.today()
    rows = []
    for eid, meta in entries.items():
        k, _ = meta["_status"]
        if k != "active":
            continue
        reasons = []
        v = meta.get("verified")
        if not v:
            reasons.append("无 verified")
        else:
            try:
                d = datetime.date.fromisoformat(str(v)[:10])
                if (today - d).days > STALE_DAYS:
                    reasons.append(f"{(today - d).days} 天未验证")
            except Exception:
                reasons.append("verified 格式错")
        s = str(meta.get("statement") or "")
        if len(s) > MAX_STMT:
            reasons.append(f"statement {len(s)} 字（> {MAX_STMT}）")
        refs = referenced.get(eid, 0)
        if meta.get("mastery") == 1 and refs >= 2:
            reasons.append(f"mastery=1 却被引用 {refs} 次")
        if reasons:
            rows.append((eid, reasons))
    return rows


def _skill_root():
    return Path(__file__).resolve().parent.parent


def selfcheck(root=None):
    """文档声明 vs 脚本常量。规范与代码各说一套时，照文档写的人会被误判合规。"""
    root = Path(root) if root else _skill_root()
    md = (root / "SKILL.md").read_text(encoding="utf-8")
    bad = []
    m = re.search(r"kind:\s*\S+\s*#\s*([^\n]+)", md)
    if m:
        doc = {x.strip() for x in re.split(r"[/／、]", m.group(1)) if x.strip()}
        if doc != KINDS:
            bad.append(f"kind 枚举：文档 {sorted(doc)} / 代码 {sorted(KINDS)}")
    else:
        bad.append("SKILL.md 找不到 kind 注释行")
    m = re.search(r"边类型[^\n]*?`proves`[^\n]*?`assumes`[^\n]*?`measures`", md)
    if not m:
        bad.append("SKILL.md 找不到三种边类型声明")
    blk = re.search(r"```yaml\n(.*?)```", md, re.S)
    opt = set(re.findall(r"`(\w+):", md.split("选填")[1].split("\n")[0])) if "选填" in md else set()
    opt |= {"strength"}
    if blk:
        keys = [ln.split(":")[0].strip() for ln in blk.group(1).splitlines()
                if ln.strip() and not ln.startswith((" ", "\t", "-")) and ":" in ln]
        missing = [k for k in REQUIRED if k not in keys]
        extra = [k for k in keys if k not in REQUIRED and k not in opt]
        if missing or extra:
            bad.append(f"字段：缺 {missing} / 多 {extra}（选填白名单 {sorted(opt)}）")
    else:
        bad.append("SKILL.md 找不到 yaml 示例块")
    m = re.search(r"\| 类型码 \| ([^|]+)\|", md)
    if m:
        codes = set(re.findall(r"([DLTEXPON])[ 定义引理定理例反例陷阱观察规范]", m.group(1) + " "))
        if len(codes) != 8:
            bad.append(f"类型码只解析到 {sorted(codes)}，应为 8 个")
    fm = root / "references/format.md"
    if fm.exists():
        t = fm.read_text(encoding="utf-8")
        m = re.search(r"schema\s*([一二三四五六七八九十])\s*字段", t)
        if m:
            n = "一二三四五六七八九十".index(m.group(1)) + 1
            if n != len(REQUIRED):
                bad.append(f"format.md 说 {m.group(1)} 字段，代码要求 {len(REQUIRED)}")
    print(f"selfcheck: {'一致' if not bad else str(len(bad)) + ' 处不一致'}")
    for b in bad:
        print("  [E]", b)
    return 1 if bad else 0


def terms(top=15):
    """同一件事换个说法写两遍时，字符串相似度查不出，但共享术语逃不掉。"""
    txt = {eid: re.sub(r"[^\u4e00-\u9fffA-Za-z]", "", m.get("statement", ""))
           for eid, m in entries.items()}
    df = {}
    for eid, s in txt.items():
        seen = set()
        for n in range(4, 7):
            for i in range(len(s) - n + 1):
                seen.add(s[i:i + n])
        for g in seen:
            df.setdefault(g, set()).add(eid)
    cand = {g: v for g, v in df.items() if len(v) >= 2}
    keep = {}
    for g in sorted(cand, key=len, reverse=True):
        if not any(g in h and cand[h] == cand[g] for h in keep):
            keep[g] = cand[g]
    rows = sorted(keep.items(), key=lambda kv: (-len(kv[1]), kv[0]))[:top]
    print(f"术语共现（≥2 条共享，取 {len(rows)} 组）：")
    if not rows:
        print("  无——各条主题互不重叠")
    for g, ids in rows:
        print(f"  {g:8s} {len(ids)} 条  {', '.join(sorted(ids))}")
    return 0


def main(argv):
    _harden_console()
    paths = [Path(a) for a in argv if not a.startswith("--")]
    as_json = "--json" in argv
    want_stale = "--stale" in argv
    want_terms = "--terms" in argv
    if "--selfcheck" in argv:
        return selfcheck(paths[0] if paths else None)
    if not paths:
        paths = [Path(".")]
    files = []
    for p in paths:
        if p.is_dir():
            files += sorted(p.rglob("*.md")) + sorted(p.rglob("*.html"))
        elif p.exists():
            files.append(p)
    skip = {"readme.md", "skill.md", "identity.md", "cheatsheet.md", "format.md",
            "examples.md", "kb.md", "claims.md", "claim-types.md",
            "lifecycle.md", "evidence.md", "maintain.md", "skeletons.md"}
    files = [f for f in files if f.name.lower() not in skip]

    for f in files:
        load_one(f)
    for eid, meta in entries.items():
        check_schema(eid, meta, meta["_body"])
    referenced, alias = check_second_pass()

    dangling, total_edges, in_db = {}, 0, 0
    for eid, meta in entries.items():
        ds = []
        for did, _ in meta["_deps"]:
            total_edges += 1
            if resolve(did, alias) in entries:
                in_db += 1
            else:
                ds.append(did)
        if ds:
            dangling[eid] = ds
            add("W", eid, f"悬空依赖 {', '.join(ds)}（借用，须在 ②/⑤/⑥ 三处可见）")

    complete = (in_db / total_edges) if total_edges else 1.0
    stale = stale_report(referenced) if want_stale else []
    issues.sort(key=lambda x: (0 if x["level"] == "E" else 1, x["id"]))

    if as_json:
        print(json.dumps({"entries": len(entries), "files": len(files),
                          "completeness": round(complete, 3), "dangling": dangling,
                          "stale": [{"id": i, "why": r} for i, r in stale],
                          "issues": issues}, ensure_ascii=False, indent=2))
    else:
        nerr = sum(1 for i in issues if i["level"] == "E")
        print(f"kbcheck: {len(entries)} 条条目 / {len(files)} 个文件，"
              f"{nerr} 错误，{len(issues)-nerr} 提示，完备度 {in_db}/{total_edges} = {complete:.2f}")
        for i in issues:
            print(f"  [{i['level']}] {i['id']:12s} {i['msg']}")
        if dangling:
            print("悬空清单:")
            for k, v in dangling.items():
                print(f"  {k} ← {', '.join(v)}")
        if want_stale:
            print(f"体检（--stale，>{STALE_DAYS} 天 / {MAX_STMT} 字）:")
            if not stale:
                print("  无")
            for eid, r in stale:
                print(f"  {eid:12s} {' · '.join(r)}")
        if want_terms:
            terms()
    return 1 if any(i["level"] == "E" for i in issues) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
