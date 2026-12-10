import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # 1. Switch to desktop preview
        desktopBtn = await page.query_selector('button[data-device="desktop"]')
        if desktopBtn:
            await desktopBtn.click()

        await page.wait_for_timeout(500)

        info = await page.evaluate("""() => {
            const S = window.Store;
            // Add 5th link
            S.state.links.push({
                id: 'lnk_youtube_5th',
                kind: 'social',
                title: 'YouTube',
                url: 'https://youtube.com',
                platform: 'youtube',
                thumbnail: 'https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=500',
                active: true,
                clicks: 10
            });
            S.commit();

            // Call window.refresh()
            window.refresh();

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
        print("DOM Info with window.refresh():", info)

        await page.wait_for_timeout(1500)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_5links_perfect.png")
        print("Captured viewer5_bento_5links_perfect.png")

        await browser.close()

asyncio.run(run())
