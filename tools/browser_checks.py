"""Optional browser checks for cases 001-003.

Automates the manual tables in each case's verification.md. Runs every check
against the reference solution (should pass) and the starter (should fail
where the brief says it is broken).

Setup (once):  python3 -m pip install playwright && python3 -m playwright install chromium
Run:           python3 tools/browser_checks.py

These complement, not replace, a visual review and real keyboard use.
"""
import asyncio, functools, http.server, json, sys, threading
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]

def serve():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass
    handler = functools.partial(Quiet, directory=str(ROOT))
    httpd = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd

BASE = ""
def rec(res,name,ok,detail=""): res.append((name,ok,detail))

async def case001(b, variant):
    res=[]; errs=[]
    pg=await b.new_page(viewport={"width":1024,"height":800}); pg.on("pageerror",lambda e:errs.append(str(e)))
    await pg.goto(f"{BASE}/001-abandoned-website/{variant}/index.html"); await pg.wait_for_timeout(300)
    for link,frag in [("Contact","#contact"),("Events","#events")]:
        try:
            await pg.click(f"nav a:has-text('{link}')", timeout=2000); await pg.wait_for_timeout(150)
            rec(res,f"{link} link -> {frag}", pg.url.endswith(frag), pg.url.split('/')[-1])
        except Exception as e: rec(res,f"{link} link -> {frag}",False,"no link: "+str(e)[:60])
    for w in (320,375,768,1024):
        await pg.set_viewport_size({"width":w,"height":800}); await pg.wait_for_timeout(100)
        ok=await pg.evaluate("document.documentElement.scrollWidth <= document.documentElement.clientWidth")
        rec(res,f"no overflow @{w}px",ok)
    btn=pg.locator("button").first
    if await btn.count()==0: rec(res,"hours toggle",False,"no button")
    else:
        async def state():
            hid=await pg.evaluate("(()=>{const p=document.getElementById('opening-hours');return p?p.hidden:null})()")
            return (hid, await btn.get_attribute("aria-expanded"), (await btn.inner_text()).strip())
        s0=await state(); rec(res,"hours hidden before click", s0[0] is True and s0[1]=="false", str(s0))
        await btn.click(); await pg.wait_for_timeout(100); s1=await state()
        rec(res,"1st click shows", s1==(False,"true","Hide opening hours"), str(s1))
        await btn.click(); await pg.wait_for_timeout(100); s2=await state()
        rec(res,"2nd click hides", s2==(True,"false","Show opening hours"), str(s2))
        await pg.keyboard.press("Tab")
        await btn.focus(); await pg.keyboard.press("Enter"); await pg.wait_for_timeout(100); s3=await state()
        rec(res,"keyboard Enter toggles", s3[1]=="true", str(s3))
    rec(res,"no uncaught errors", not errs, "; ".join(errs)[:120])
    await pg.close(); return res

async def case002(b, variant):
    res=[]; errs=[]
    key=f"source-lab.case002.{variant}.v1"
    ctx=await b.new_context(); pg=await ctx.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
    url=f"{BASE}/002-disappearing-data/{variant}/index.html"
    await pg.goto(url); await pg.wait_for_timeout(200)
    async def add(t): await pg.fill("#title",t); await pg.click("#entry-form button[type=submit]"); await pg.wait_for_timeout(120)
    async def items(): return [ (await li.inner_text()) for li in await pg.locator("#entries li").all() ]
    await add("Moon Atlas"); await add("River Songs")
    await pg.reload(); await pg.wait_for_timeout(200); it=await items()
    rec(res,"two titles survive reload", sum("Moon Atlas" in x for x in it)==1 and sum("River Songs" in x for x in it)==1, str(it))
    rm=pg.locator("#entries li:has-text('Moon Atlas') button")
    if await rm.count(): await rm.first.click(); await pg.wait_for_timeout(100)
    await pg.reload(); await pg.wait_for_timeout(200); it=await items()
    rec(res,"remove one, reload, other remains", len(it)==1 and "River Songs" in it[0], str(it))
    await add("Twin"); await add("Twin")
    rmt=pg.locator("#entries li:has-text('Twin') button")
    if await rmt.count(): await rmt.first.click(); await pg.wait_for_timeout(100)
    await pg.reload(); await pg.wait_for_timeout(200); it=await items()
    rec(res,"duplicate: remove one leaves one", sum("Twin" in x for x in it)==1, str(it))
    n=len(it); await pg.fill("#title","   "); await pg.locator("#entry-form").evaluate("f=>f.requestSubmit()"); await pg.wait_for_timeout(120)
    rec(res,"whitespace-only not added", len(await items())==n, str(len(await items())))
    await add("<b>Test</b>"); bold=await pg.locator("#entries b").count(); txt=any("<b>Test</b>" in x for x in await items())
    rec(res,"markup shown as text", bold==0 and txt, f"bold_elems={bold} literal={txt}")
    for bad in ["[", '{"a":1}']:
        await pg.evaluate(f"localStorage.setItem({json.dumps(key)}, {json.dumps(bad)})"); await pg.reload(); await pg.wait_for_timeout(200)
        await add("After corruption"); stored=await pg.evaluate(f"localStorage.getItem({json.dumps(key)})")
        status=(await pg.text_content("#status") or "").strip()
        rec(res,f"corrupt {bad!r} preserved + status shown", stored==bad and len(status)>0, f"stored={stored!r} status={status[:50]!r}")
    await pg.evaluate(f"localStorage.removeItem({json.dumps(key)})"); await pg.reload(); await pg.wait_for_timeout(200)
    await add("Fresh start"); await pg.reload(); await pg.wait_for_timeout(200)
    rec(res,"works again after reset", any("Fresh start" in x for x in await items()), str(await items()))
    rec(res,"no uncaught errors", not errs, "; ".join(errs)[:120])
    await ctx.close(); return res

async def case003(b, variant):
    res=[]; errs=[]
    pg=await b.new_page(); pg.on("pageerror",lambda e:errs.append(str(e)))
    url=f"{BASE}/003-broken-checkout/{variant}/index.html"
    async def run(q,sc,wait=2500,clicks=1):
        await pg.goto(url); await pg.wait_for_timeout(200)
        await pg.fill("#quantity",str(q)); await pg.select_option("#scenario",sc)
        for _ in range(clicks): await pg.click("#submit", timeout=1000, force=True) if True else None
        await pg.wait_for_timeout(wait)
        return (await pg.text_content("#status") or "").strip(), int(await pg.text_content("#calls")), await pg.is_enabled("#submit")
    for q in (1,5):
        s,c,en=await run(q,"ok"); rec(res,f"success qty {q} -> DEMO id", "DEMO" in s, s[:60])
    for sc,label in [("sold-out","out of stock"),("offline","offline"),("invalid","unexpected")]:
        s,c,en=await run(1,sc); rec(res,f"{label}: no confirmation, button re-enabled", not s.startswith("Reservation confirmed") and en and len(s)>0, s[:60])
    for q in ("0","6","1.5",""):
        s,c,en=await run(q,"ok",wait=600); rec(res,f"qty {q!r} blocked, 0 API calls", c==0, f"calls={c} status={s[:40]!r}")
    s,c,en=await run(1,"ok",clicks=4); rec(res,"4 rapid clicks -> 1 API call", c==1, f"calls={c}")
    await pg.goto(url); await pg.wait_for_timeout(200); await pg.select_option("#scenario","offline"); await pg.click("#submit"); await pg.wait_for_timeout(2500)
    await pg.select_option("#scenario","ok"); await pg.click("#submit"); await pg.wait_for_timeout(2500)
    s=(await pg.text_content("#status") or "")
    rec(res,"retry after failure succeeds", "DEMO" in s, s[:60])
    live=await pg.get_attribute("#status","aria-live"); role=await pg.get_attribute("#status","role")
    rec(res,"status announced (role/aria-live)", live=="polite" or role=="status", f"role={role} live={live}")
    rec(res,"no uncaught errors", not errs, "; ".join(errs)[:120])
    await pg.close(); return res

# The starter must fail these checks; anything else passing is fine.
EXPECTED_STARTER_FAILURES = {
    "001": {"Contact link -> #contact", "no overflow @320px", "no overflow @375px", "no overflow @768px",
            "1st click shows", "keyboard Enter toggles", "no uncaught errors"},
    "002": {"two titles survive reload", "remove one, reload, other remains", "duplicate: remove one leaves one",
            "corrupt '[' preserved + status shown", "corrupt '{\"a\":1}' preserved + status shown", "works again after reset"},
    "003": {"out of stock: no confirmation, button re-enabled", "offline: no confirmation, button re-enabled",
            "unexpected: no confirmation, button re-enabled", "4 rapid clicks -> 1 API call"},
}

async def main():
    global BASE
    httpd = serve()
    BASE = f"http://127.0.0.1:{httpd.server_port}/cases"
    problems = 0
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for case, fn in [("001", case001), ("002", case002), ("003", case003)]:
            for variant in ("solution", "starter"):
                results = await fn(b, variant)
                print(f"\n## Case {case} {variant}: {sum(r[1] for r in results)}/{len(results)} pass")
                for name, ok, detail in results:
                    print(f"  {'PASS' if ok else 'FAIL'}  {name}" + (f"   [{detail}]" if not ok and detail else ""))
                failed = {name for name, ok, _ in results if not ok}
                if variant == "solution" and failed:
                    problems += 1
                    print("  !! the reference solution should pass every check")
                if variant == "starter" and failed != EXPECTED_STARTER_FAILURES[case]:
                    problems += 1
                    print(f"  !! starter failures differ from the brief. Unexpected: {sorted(failed - EXPECTED_STARTER_FAILURES[case])}; missing: {sorted(EXPECTED_STARTER_FAILURES[case] - failed)}")
        await b.close()
    httpd.shutdown()
    print("\nAll cases behave as described." if not problems else f"\n{problems} problem(s) found.")
    return int(bool(problems))

if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
