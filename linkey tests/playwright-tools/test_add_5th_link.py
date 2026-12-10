import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # In page context, add a 5th link to Store and re-render
        info = await page.evaluate("""() => {
            const S = window.Store;
            // Add a 5th link
            S.addLink({
                title: 'Showcase Project',
                url: 'https://youtube.com',
                platform: 'youtube',
                thumbnail: 'https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=500',
                active: true
            });

            // Switch to desktop preview
            if (!S.state.ui) S.state.ui = {};
            S.state.ui.previewDevice = 'desktop';

            if (window.App && window.App.navigate) {
                window.App.navigate('links');
            }

            const grid = document.querySelector('.desktop-tablet-grid');
            if (!grid) return 'No grid';
            return {
                count: S.state.links.length,
                gridClass: grid.className,
                children: Array.from(grid.children).map(c => ({
                    className: c.className,
                    col: window.getComputedStyle(c).gridColumn,
                    row: window.getComputedStyle(c).gridRow
                }))
            };
        }""")
        print("DOM Info with 5 links added via Store:", info)
        await page.wait_for_timeout(1500)

        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_real_added.png")
        print("Captured screenshot.")

        await browser.close()

asyncio.run(run())
