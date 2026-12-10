import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # Switch to Desktop preview
        desktopBtn = await page.query_selector('button[data-device="desktop"]')
        if desktopBtn:
            await desktopBtn.click()
            await page.wait_for_timeout(500)

        # Click the "Grid" layout button under "Layout style"
        gridBtn = await page.query_selector('button[data-action="set-layout"][data-layout="grid"], button:has-text("Grid")')
        if gridBtn:
            print("Found Grid button, clicking...")
            await gridBtn.click()
        else:
            print("Grid button not found via selector, selecting via Store...")
            await page.evaluate("""() => {
                if (window.Store && window.Store.state) {
                    if (!window.Store.state.profile) window.Store.state.profile = {};
                    window.Store.state.profile.desktopLayout = 'grid';
                    window.Store.setLayout('grid');
                    if (window.refresh) window.refresh();
                }
            }""")

        await page.wait_for_timeout(1500)

        # Inspect DOM of desktop-grid-container
        gridInfo = await page.evaluate("""() => {
            const container = document.querySelector('.desktop-grid-container');
            if (!container) return 'No .desktop-grid-container found';
            const cards = Array.from(container.querySelectorAll('.desktop-grid-card')).map(c => ({
                text: c.innerText.trim(),
                className: c.className,
                style: c.getAttribute('style'),
                bg: window.getComputedStyle(c).backgroundImage
            }));
            return {
                cardsCount: cards.length,
                cards: cards
            };
        }""")
        print("Grid DOM Info:", gridInfo)

        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/grid_layout_current.png")
        print("Captured grid_layout_current.png")

        await browser.close()

asyncio.run(run())
