import asyncio
from playwright.async_api import async_playwright

async def test_scroll():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(
            viewport={"width": 375, "height": 812},
            has_touch=True,
            is_mobile=True
        )
        page = await ctx.new_page()
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)

        # 1. Check window.scrollY initially
        y0 = await page.evaluate("window.scrollY")
        print("Initial window.scrollY:", y0)

        # 2. Check layout scroll height
        doc_height = await page.evaluate("document.documentElement.scrollHeight")
        win_height = await page.evaluate("window.innerHeight")
        print(f"Document scrollHeight: {doc_height}, window innerHeight: {win_height}")

        # 3. Touch scroll via mouse wheel
        await page.mouse.wheel(0, 400)
        await page.wait_for_timeout(400)
        y_after_wheel = await page.evaluate("window.scrollY")
        print("window.scrollY after wheel scroll:", y_after_wheel)

        # 4. Programmatic window.scrollTo(0, 300)
        await page.evaluate("window.scrollTo(0, 300)")
        y_programmatic = await page.evaluate("window.scrollY")
        print("window.scrollY after scrollTo(0, 300):", y_programmatic)

        # 5. Tap a toggle (Instagram active switch) which triggers refresh()
        toggle = await page.query_selector('.link-card input[type="checkbox"]')
        if toggle:
            print("Found toggle, clicking...")
            await toggle.click()
            await page.wait_for_timeout(400)
            y_after_toggle = await page.evaluate("window.scrollY")
            print("window.scrollY after toggle refresh():", y_after_toggle)

        # Take screenshot when scrolled to prove it scrolled smoothly
        await page.screenshot(path=r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\responsive_mobile_scrolled.png")
        print("Captured scrolled screenshot successfully!")

        await b.close()

asyncio.run(test_scroll())
