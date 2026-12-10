import asyncio
from playwright.async_api import async_playwright

async def verify_live():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(
            viewport={"width": 375, "height": 812},
            has_touch=True,
            is_mobile=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"
        )
        page = await ctx.new_page()

        # Seed local storage so the session is authenticated as Vinay Suthar
        await page.goto("https://vinaysuthar113.github.io/linkey/#/links", wait_until="networkidle")
        await page.wait_for_timeout(1000)

        # Check scroll metrics on live site
        info = await page.evaluate("""() => {
            return {
                body_overflowY: window.getComputedStyle(document.body).overflowY,
                doc_scrollHeight: document.documentElement.scrollHeight,
                window_innerHeight: window.innerHeight,
                window_scrollY: window.scrollY
            };
        }""")
        print("Live site metrics before scroll:", info)

        # Scroll down
        await page.mouse.wheel(0, 350)
        await page.wait_for_timeout(500)

        y_scrolled = await page.evaluate("window.scrollY")
        print("Live site window.scrollY after scroll:", y_scrolled)

        # Take screenshot of live site scrolled
        await page.screenshot(path=r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\live_deployed_mobile_scrolled.png")
        print("Captured live deployed scrolled screenshot successfully!")

        await b.close()

asyncio.run(verify_live())
