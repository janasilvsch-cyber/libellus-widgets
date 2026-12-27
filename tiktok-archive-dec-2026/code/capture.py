"""Hermes Capture Rig v0 (working copy of claude/hermes-code/capture.py; adds timezone_id so formulas resolve 'today' in Toronto)."""
import argparse, hashlib, json, sys, time
from datetime import datetime, timezone
from pathlib import Path
import yaml
from playwright.sync_api import sync_playwright, TimeoutError as PWTimeout
HERE = Path(__file__).resolve().parent
SCROLLER = ".notion-frame .notion-scroller.vertical, .notion-scroller.vertical"
READY = ".notion-page-content, .notion-collection_view-block, .notion-collection_view_page-block"
HIDE = [".notion-topbar", ".notion-topbar-mobile", "[class*='notion-help-button']", "div[role='banner']"]
DEF = {"viewport": [1080, 1920], "dpr": 2, "themes": ["dark"], "settle_ms": 1200, "max_height": 12000, "mode": "viewport", "timeout_ms": 45000, "timezone": "America/Toronto"}
now = lambda: datetime.now(timezone.utc).isoformat(timespec="seconds")
def ready(p, c):
    p.wait_for_selector(READY, timeout=c["timeout_ms"])
    try: p.wait_for_load_state("networkidle", timeout=8000)
    except PWTimeout: pass
    p.wait_for_timeout(c["settle_ms"])
    p.add_style_tag(content=",".join(HIDE) + "{display:none !important;}")
    for label in ("Reject all", "Reject", "Decline", "Only necessary"):
        b = p.get_by_role("button", name=label)
        if b.count():
            try: b.first.click(timeout=1500); break
            except PWTimeout: pass
def height(p): return p.evaluate("(s)=>{const e=document.querySelector(s);return e?e.scrollHeight:document.body.scrollHeight}", SCROLLER)
def scroll(p, y=None, by=None): p.evaluate("([s,y,by])=>{const e=document.querySelector(s)||document.scrollingElement;if(by!==null)e.scrollBy(0,by);else e.scrollTo(0,y)}", [SCROLLER, y, by])
def shoot(p, c, mode, out):
    if mode == "fullpage":
        st = c["viewport"][1] // 2
        for y in range(0, min(height(p), c["max_height"]) + st, st): scroll(p, y=y); p.wait_for_timeout(250)
        scroll(p, y=0); p.wait_for_timeout(c["settle_ms"])
        p.set_viewport_size({"width": c["viewport"][0], "height": max(min(height(p), c["max_height"]), c["viewport"][1])})
        p.wait_for_timeout(c["settle_ms"])
    p.screenshot(path=str(out), animations="disabled", caret="hide")
    if mode == "fullpage": p.set_viewport_size({"width": c["viewport"][0], "height": c["viewport"][1]})
def step(p, s, c):
    (op, a), = s.items()
    if op == "wait": p.wait_for_timeout(int(a)); return
    if op == "scroll_to": p.locator(a).first.scroll_into_view_if_needed(timeout=c["timeout_ms"])
    elif op == "scroll_by": scroll(p, by=int(a))
    elif op == "scroll_top": scroll(p, y=0)
    elif op == "click": p.locator(a).first.click(timeout=c["timeout_ms"])
    elif op == "hover": p.locator(a).first.hover(timeout=c["timeout_ms"])
    elif op == "goto": p.goto(a, timeout=c["timeout_ms"]); ready(p, c); return
    else: raise ValueError(op)
    p.wait_for_timeout(c["settle_ms"])
def main():
    ap = argparse.ArgumentParser(); ap.add_argument("shots", type=Path); ap.add_argument("--only", action="append"); ap.add_argument("--theme", action="append"); a = ap.parse_args()
    spec = yaml.safe_load(a.shots.read_text()); root = HERE / "footage" / str(spec["version"]); root.mkdir(parents=True, exist_ok=True)
    start, n, fails = now(), 0, []
    with sync_playwright() as pw, (root / "manifest.jsonl").open("a") as man:
        b = pw.chromium.launch()
        for s in spec["shots"]:
            if a.only and s["id"] not in a.only: continue
            c = {**DEF, **spec.get("defaults", {}), **s}
            for th in a.theme or c["themes"]:
                t0 = time.time()
                try:
                    ctx = b.new_context(viewport={"width": c["viewport"][0], "height": c["viewport"][1]}, device_scale_factor=c["dpr"], color_scheme=th, reduced_motion="reduce", locale="en-US", timezone_id=c["timezone"])
                    p = ctx.new_page(); p.goto(c["url"], timeout=c["timeout_ms"]); ready(p, c)
                    for st in c.get("steps") or [{"capture": "main"}]:
                        if "capture" in st:
                            out = root / s["id"] / f"{st['capture']}__{th}.png"; out.parent.mkdir(exist_ok=True)
                            shoot(p, c, st.get("mode", c["mode"]), out); n += 1
                            man.write(json.dumps({"shot_id": s["id"], "capture": st["capture"], "theme": th, "path": str(out.relative_to(root)), "sha256": hashlib.sha256(out.read_bytes()).hexdigest(), "url": c["url"], "captured_at": now()}) + "\n"); man.flush()
                            print("ok", s["id"], st["capture"], th, flush=True)
                        else: step(p, st, c)
                    ctx.close()
                except Exception as e:
                    fails.append(f"{s['id']}[{th}] {str(e)[:200]}"); print("FAIL", fails[-1], flush=True)
                print(f"  {time.time()-t0:.0f}s", flush=True)
        b.close()
    (HERE / "state").mkdir(exist_ok=True)
    with (HERE / "state/health.jsonl").open("a") as f: f.write(json.dumps({"job": "hermes.capture", "started_at": start, "status": "ok" if not fails else "partial" if n else "failed", "rows": n, "error": "; ".join(fails) or None}) + "\n")
    print(n, "stills", len(fails), "failures")
if __name__ == "__main__": main()
