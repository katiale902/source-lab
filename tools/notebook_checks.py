"""Optional isolated Chromium regression checks for the case desk notebook.
Run from repository root: python3 tools/notebook_checks.py
Uses synthetic notes, disposable contexts and a loopback-only server.
"""
import asyncio
from browser_checks import serve
from playwright.async_api import async_playwright, expect

KEY = "source-lab-v1"

async def main():
    server = serve()
    url = f"http://127.0.0.1:{server.server_port}/index.html"
    try:
        async with async_playwright() as p:
            browser = await p.chromium.launch()
            async def context():
                ctx = await browser.new_context(service_workers="block")
                await ctx.route("**/*", lambda route: route.continue_() if route.request.url.startswith(url.rsplit("/", 1)[0] + "/") else route.abort())
                return ctx
            ctx = await context()
            page = await ctx.new_page()
            errors = []
            page.on("pageerror", lambda error: errors.append(str(error)))
            await page.goto(url)
            await page.locator("#notes").fill("Synthetic case one")
            await page.locator("#complete").click()
            await page.locator("#reveal").click()
            revealed = await page.locator("#hints").inner_text()
            assert revealed.strip() and revealed != "No hints revealed."
            await page.locator("#cases button").nth(1).click()
            await expect(page.locator("#hints")).to_have_text("No hints revealed.")
            await expect(page.locator("#notes")).to_have_value("")
            await page.locator("#notes").fill("Synthetic case two")
            await page.reload()
            await expect(page.locator("#notes")).to_have_value("Synthetic case one")
            await expect(page.locator("#count")).to_have_text("1 of 5 complete")
            await expect(page.locator("#hints")).to_have_text(revealed)
            await page.locator("#cases button").nth(1).click()
            await expect(page.locator("#notes")).to_have_value("Synthetic case two")
            print("PASS persistence and case separation")
            for bad in ["[", '{"done":[],"notes":[],"hints":{}}']:
                await page.evaluate("([key,value]) => localStorage.setItem(key,value)", [KEY,bad])
                await page.reload()
                await expect(page.locator("#storage-status")).to_contain_text("preserved")
                await page.locator("#notes").fill("Temporary note")
                await page.locator("#complete").click()
                await page.locator("#reveal").click()
                assert await page.evaluate("key => localStorage.getItem(key)", KEY) == bad
            assert not errors, errors
            print("PASS malformed snapshot preservation")
            other = await context()
            fresh = await other.new_page()
            await fresh.goto(url)
            await expect(fresh.locator("#notes")).to_have_value("")
            await expect(fresh.locator("#count")).to_have_text("0 of 5 complete")
            print("PASS separate browser context isolation")
            await other.close()
            await ctx.close()
            denied = await context()
            await denied.add_init_script("Storage.prototype.setItem = function(){throw new DOMException('Synthetic quota failure','QuotaExceededError')}")
            page = await denied.new_page()
            await page.goto(url)
            await page.locator("#notes").fill("Temporary quota note")
            await expect(page.locator("#storage-status")).to_contain_text("temporary")
            await expect(page.locator("#notes")).to_have_value("Temporary quota note")
            assert await page.evaluate("key => localStorage.getItem(key)", KEY) is None
            print("PASS storage write failure warning")
            await denied.close()
            unreadable = await context()
            await unreadable.add_init_script("""(() => {
                const original = Storage.prototype.getItem;
                Storage.prototype.getItem = function(key) {
                    if (key === 'source-lab-v1') throw new DOMException('Synthetic read denial', 'SecurityError');
                    return original.call(this, key);
                };
            })()""")
            page = await unreadable.new_page()
            await page.goto(url)
            await expect(page.locator("#storage-status")).to_contain_text("temporary")
            await page.locator("#notes").fill("Synthetic read denial note")
            await expect(page.locator("#notes")).to_have_value("Synthetic read denial note")
            assert await page.evaluate("key => Object.keys(localStorage).includes(key)", KEY) is False
            print("PASS storage read denial prevents writes")
            await unreadable.close()
            await browser.close()
    finally:
        server.shutdown()
        server.server_close()

if __name__ == "__main__":
    asyncio.run(main())
