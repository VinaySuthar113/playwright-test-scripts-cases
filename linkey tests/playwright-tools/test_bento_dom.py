import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/links", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        await page.evaluate("""() => {
            if (window.Store && window.Store.state && window.Store.state.profile) {
                window.Store.state.profile.desktopLayout = 'bento';
                window.Store.save();
            }
        }""")
        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/preview", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1500)

        classes = await page.evaluate("""() => {
            const mockup = document.querySelector('.bio-page .desktop-tablet-mockup');
            const grids = Array.from(document.querySelectorAll('.bio-page [class*="desktop-tablet-grid"]')).map(el => el.className);
            return {
                mockupClass: mockup ? mockup.className : 'none',
                grids: grids
            };
        }""")
        print("Bento Mode DOM details:", classes)
        await browser.close()

asyncio.run(run())
