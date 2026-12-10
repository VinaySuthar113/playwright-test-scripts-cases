import asyncio
from playwright.async_api import async_playwright

async def test_scroll():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(viewport={"width": 375, "height": 812}, has_touch=True)
        page = await ctx.new_page()
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)

        # Check scroll metrics on window, body, .app-root, #scroller
        metrics = await page.evaluate("""() => {
            const scroller = document.getElementById("scroller");
            const app = document.getElementById("app");
            return {
                window_innerHeight: window.innerHeight,
                document_scrollHeight: document.documentElement.scrollHeight,
                body_scrollHeight: document.body.scrollHeight,
                body_overflow: window.getComputedStyle(document.body).overflowY,
                html_overflow: window.getComputedStyle(document.documentElement).overflowY,
                app_scrollHeight: app ? app.scrollHeight : 0,
                app_clientHeight: app ? app.clientHeight : 0,
                app_overflow: app ? window.getComputedStyle(app).overflowY : null,
                scroller_scrollHeight: scroller ? scroller.scrollHeight : 0,
                scroller_clientHeight: scroller ? scroller.clientHeight : 0,
                scroller_overflow: scroller ? window.getComputedStyle(scroller).overflowY : null,
            };
        }""")
        print("Metrics before scroll:", metrics)

        # Try scrolling window
        await page.evaluate("window.scrollTo(0, 500)")
        scrollY = await page.evaluate("window.scrollY")
        print("Window scrollY after window.scrollTo(0, 500):", scrollY)

        # Try scrolling .app-root
        await page.evaluate("""() => {
            const app = document.getElementById("app");
            if (app) app.scrollTop = 500;
        }""")
        appScrollTop = await page.evaluate("""() => {
            const app = document.getElementById("app");
            return app ? app.scrollTop : 0;
        }""")
        print("App scrollTop after app.scrollTop = 500:", appScrollTop)

        # Try scrolling #scroller
        await page.evaluate("""() => {
            const s = document.getElementById("scroller");
            if (s) s.scrollTop = 500;
        }""")
        scrollerScrollTop = await page.evaluate("""() => {
            const s = document.getElementById("scroller");
            return s ? s.scrollTop : 0;
        }""")
        print("Scroller scrollTop after scroller.scrollTop = 500:", scrollerScrollTop)

        await b.close()

asyncio.run(test_scroll())
