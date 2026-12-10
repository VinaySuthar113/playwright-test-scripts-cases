import asyncio
from playwright.async_api import async_playwright

async def verify_live_dashboard():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(
            viewport={"width": 375, "height": 812},
            has_touch=True,
            is_mobile=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"
        )
        page = await ctx.new_page()

        # Open login page and sign in
        await page.goto("https://vinaysuthar113.github.io/linkey/#/login", wait_until="networkidle")
        await page.wait_for_timeout(500)

        # Enter email/username
        await page.fill('input[type="text"], input[name="email"], input[placeholder*="Email"]', "vinaysuthar")
        await page.click('button:has-text("Confirm"), button[type="submit"]')
        await page.wait_for_timeout(1000)

        current_url = page.url
        print("Logged in, current URL:", current_url)

        # Check scroll metrics on live dashboard
        info = await page.evaluate("""() => {
            return {
                body_overflowY: window.getComputedStyle(document.body).overflowY,
                doc_scrollHeight: document.documentElement.scrollHeight,
                window_innerHeight: window.innerHeight,
                window_scrollY: window.scrollY
            };
        }""")
        print("Live Dashboard metrics before scroll:", info)

        # Scroll down
        await page.mouse.wheel(0, 400)
        await page.wait_for_timeout(500)

        y_scrolled = await page.evaluate("window.scrollY")
        print("Live Dashboard window.scrollY after 400 wheel:", y_scrolled)

        # Take screenshot
        await page.screenshot(path=r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\live_dashboard_mobile_scrolled.png")
        print("Captured live dashboard scrolled screenshot successfully!")

        await b.close()

asyncio.run(verify_live_dashboard())
