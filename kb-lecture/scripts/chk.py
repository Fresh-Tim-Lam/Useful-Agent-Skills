"""渲染闸门：渲染四指标（err / ov / tblOv / NAV MISSING）必须全零。

平台说明：
- Chromium 路径可配置：优先环境变量 CHROMIUM_BIN，其次常见安装路径与 PATH。
- 找不到 Chromium / 未安装 playwright / 目标 HTML 不存在时，打印原因并以退出码 2 结束。
  退出码语义：0 = 通过；1 = 渲染指标不达标；2 = 闸门无法执行（**不是通过**）。
"""

import asyncio
import json
import os
import shutil
import sys
from pathlib import Path


def _harden_console():
    """把 stdout/stderr 切到 UTF-8；切不动至少不因编码错误中断报错路径。"""
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            try:
                stream.reconfigure(errors="replace")
            except Exception:
                pass


_harden_console()

d = Path(__file__).resolve().parent
# chk.py 放在 <name>_parts/ 里：此时 d 就是 parts 目录；
# 若放在 scripts/ 里，则回退到上一层
root = d if d.name.endswith("_parts") else d.parent

# target html: sibling of *_parts directory
name = root.name.replace("_parts", "")
html_path = root.parent / (name + ".html")


def skip(msg):
    """闸门无法执行：明确报错并退出 2，不能当作渲染通过。"""
    print("chk: " + msg, file=sys.stderr)
    print("chk: 渲染闸门未执行，不能当作通过（退出码 2）。", file=sys.stderr)
    sys.exit(2)


def find_chromium():
    env = os.environ.get("CHROMIUM_BIN", "").strip()
    if env:
        if not os.path.exists(env):
            skip("CHROMIUM_BIN 指向的文件不存在: " + env)
        return env
    candidates = [
        "/usr/local/bin/chromium",
        "/usr/bin/chromium",
        "/usr/bin/chromium-browser",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/Applications/Chromium.app/Contents/MacOS/Chromium",
        os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"),
                     "Google", "Chrome", "Application", "chrome.exe"),
        os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                     "Google", "Chrome", "Application", "chrome.exe"),
        os.path.join(os.environ.get("ProgramFiles(x86)", r"C:\Program Files (x86)"),
                     "Microsoft", "Edge", "Application", "msedge.exe"),
        os.path.join(os.environ.get("ProgramFiles", r"C:\Program Files"),
                     "Microsoft", "Edge", "Application", "msedge.exe"),
    ]
    for c in candidates:
        if c and os.path.exists(c):
            return c
    for exe in ("chromium", "chromium-browser", "google-chrome",
                "google-chrome-stable", "msedge", "chrome"):
        found = shutil.which(exe)
        if found:
            return found
    skip("找不到 Chromium。设置 CHROMIUM_BIN=/path/to/chrome，或安装 Playwright 的 chromium。")


try:
    from playwright.async_api import async_playwright
except ImportError:
    skip("未安装 playwright（pip install playwright && playwright install chromium）")


async def main():
    if not html_path.is_file():
        skip("目标讲义不存在: %s（期望与 *_parts/ 同级）" % html_path)
    chromium = find_chromium()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path=chromium)
        pg = await b.new_page(viewport={'width': 1200, 'height': 900})
        await pg.goto(html_path.as_uri())
        for _ in range(10):
            await pg.wait_for_timeout(1500)
            if await pg.evaluate("document.querySelectorAll('.katex').length") > 0:
                break
        r = await pg.evaluate("""() => ({
          katex: document.querySelectorAll('.katex').length,
          err: document.querySelectorAll('.katex-error').length,
          errs: [...document.querySelectorAll('.katex-error')].slice(0,8).map(e=>e.textContent.trim().slice(0,90)),
          ov: document.body.scrollWidth - document.documentElement.clientWidth,
          tblOv: [...document.querySelectorAll('table')].filter(t=>t.scrollWidth>t.parentElement.clientWidth+1).length,
          secs: [...document.querySelectorAll('section.sec')].map(x=>x.id),
          navs: [...document.querySelectorAll('nav a')].map(a=>a.getAttribute('href'))
        })""")
        print(json.dumps(r, ensure_ascii=False))
        # ov = body 宽 - 视口宽，负值表示没有横向溢出；只有 >0 才算溢出
        bad = r['err'] or max(0, r['ov']) or r['tblOv']
        miss = [s for s in r['secs'] if '#' + s not in r['navs']]
        if miss:
            print('NAV MISSING:', miss)
        await b.close()
        sys.exit(1 if (bad or miss) else 0)


asyncio.run(main())
