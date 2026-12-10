import asyncio
from playwright.async_api import async_playwright

async def test_live_scrolling():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(
            viewport={"width": 375, "height": 812},
            has_touch=True,
            is_mobile=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"
        )
        page = await ctx.new_page()

        # Test both local and live site
        for url in ["http://127.0.0.1:5200/#/links", "https://vinaysuthar113.github.io/linkey/#/links"]:
            print(f"\n--- Testing URL: {url} ---")
            await page.goto(url, wait_until="networkidle")
            await page.wait_for_timeout(1000)

            # Check styles and scroll heights
            info = await page.evaluate("""() => {
                const doc = document.documentElement;
                const body = document.body;
                const app = document.getElementById("app");
                const scroller = document.getElementById("scroller");
                const main = document.querySelector(".main");
                const mainCol = document.querySelector(".main-column");

                return {
                    doc_overflowY: window.getComputedStyle(doc).overflowY,
                    body_overflowY: window.getComputedStyle(body).overflowY,
                    body_height: window.getComputedStyle(body).height,
                    app_overflowY: app ? window.getComputedStyle(app).overflowY : null,
                    app_height: app ? window.getComputedStyle(app).height : null,
                    app_scrollHeight: app ? app.scrollHeight : null,
                    app_clientHeight: app ? app.clientHeight : null,
                    main_overflowY: main ? window.getComputedStyle(main).overflowY : null,
                    main_height: main ? window.getComputedStyle(main).height : null,
                    mainCol_overflowY: mainCol ? window.getComputedStyle(mainCol).overflowY : null,
                    mainCol_height: mainCol ? window.getComputedStyle(mainCol).height : null,
                    scroller_overflowY: scroller ? window.getComputedStyle(scroller).overflowY : null,
                    scroller_height: scroller ? window.getComputedStyle(scroller).height : null,
                    scroller_scrollHeight: scroller ? scroller.scrollHeight : null,
                    scroller_clientHeight: scroller ? scroller.clientHeight : null,
                    window_scrollY: window.scrollY
                };
            }""")
            print("Layout info:", info)

            # Test touch drag gesture (swipe up from center to scroll down)
            print("Simulating touch drag scroll...")
            await page.touchscreen.tap(187, 500)
            # Drag from y=500 to y=100
            await page.mouse.move(187, 500)
            await page.mouse.down()
            for y in range(500, 100, -20):
                await page.mouse.move(187, y)
                await page.wait_for_timeout(20)
            await page.mouse.up()
            await page.wait_for_timeout(500)

            scroll_after_touch = await page.evaluate("""() => {
                const app = document.getElementById("app");
                const scroller = document.getElementById("scroller");
                return {
                    window_scrollY: window.scrollY,
                    body_scrollTop: document.body.scrollTop,
                    doc_scrollTop: document.documentElement.scrollTop,
                    app_scrollTop: app ? app.scrollTop : null,
                    scroller_scrollTop: scroller ? scroller.scrollTop : null
                };
            }""")
            print("Scroll positions after touch drag:", scroll_after_touch)

            # Test mouse wheel
            await page.mouse.wheel(0, 400)
            await page.wait_for_timeout(500)
            scroll_after_wheel = await page.evaluate("""() => {
                const app = document.getElementById("app");
                const scroller = document.getElementById("scroller");
                return {
                    window_scrollY: window.scrollY,
                    app_scrollTop: app ? app.scrollTop : null,
                    scroller_scrollTop: scroller ? scroller.scrollTop : null
                };
            }""")
            print("Scroll positions after wheel:", scroll_after_wheel)

        await b.close()

asyncio.run(test_live_scrolling())
