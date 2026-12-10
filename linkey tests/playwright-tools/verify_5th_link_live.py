import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # 1. Click desktop device toggle button
        desktopBtn = await page.query_selector('button[data-device="desktop"]')
        if desktopBtn:
            await desktopBtn.click()
            print("Switched to desktop preview")

        await page.wait_for_timeout(500)

        # 2. Add 5th link in browser context
        info = await page.evaluate("""() => {
            const S = window.Store;
            S.addLink({
                title: 'Showcase Project',
                url: 'https://youtube.com',
                platform: 'youtube',
                thumbnail: 'https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=500',
                active: true
            });
            // Re-render
            if (window.App && window.App.navigate) {
                window.App.navigate('links');
            }
            const grid = document.querySelector('.desktop-tablet-grid');
            return {
                gridClass: grid ? grid.className : 'null',
                children: grid ? Array.from(grid.children).map(c => ({
                    className: c.className,
                    col: window.getComputedStyle(c).gridColumn,
                    row: window.getComputedStyle(c).gridRow
                })) : []
            };
        }""")
        print("DOM Info after adding 5th link:", info)

        await page.wait_for_timeout(1500)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_live_verified.png")
        print("Captured viewer5_bento_live_verified.png")

        await browser.close()

asyncio.run(run())
