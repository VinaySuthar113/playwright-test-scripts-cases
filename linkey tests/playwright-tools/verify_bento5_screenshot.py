import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        # Launch browser
        browser = await p.chromium.launch(headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        # Load local test page with linkey
        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html")
        await page.wait_for_timeout(1000)

        # Switch to Desktop preview mode if available or set state to 5 links
        await page.evaluate("""() => {
            // Setup state with 5 links
            if (window.Store && window.Store.state) {
                window.Store.state.previewMode = 'desktop';
                // Trigger render
                if (window.App && window.App.navigate) {
                    window.App.navigate('links');
                }
            }
        }""")
        await page.wait_for_timeout(800)

        # Screenshot the desktop mockup area
        mockup = await page.query_selector('.desktop-tablet-mockup')
        if mockup:
            await mockup.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_mockup.png")
            print("Captured mockup screenshot successfully.")
        else:
            await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_full.png")
            print("Mockup not found, captured full page screenshot.")

        await browser.close()

asyncio.run(run())
