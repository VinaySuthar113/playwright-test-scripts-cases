import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/links", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # Set desktopLayout to bento
        await page.evaluate("""() => {
            if (window.Store && window.Store.state && window.Store.state.profile) {
                window.Store.state.profile.desktopLayout = 'bento';
                window.Store.save();
            }
        }""")

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/preview", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1500)

        bentoMetrics = await page.evaluate("""() => {
            const tiles = Array.from(document.querySelectorAll('.desktop-bento-tile'));
            return tiles.map((t, i) => {
                const rect = t.getBoundingClientRect();
                const title = t.querySelector('.desktop-bento__bar-title, .desktop-bento__pill-title, .desktop-bento__name, .desktop-bento__arch-title, .desktop-bento__tour-label, .desktop-bento-tile__title');
                const comp = window.getComputedStyle(t);
                return {
                    i: i,
                    className: t.className,
                    title: title ? title.textContent.trim() : (t.innerText.split('\\n')[0] || ''),
                    height: rect.height,
                    color: comp.color,
                    titleColor: title ? window.getComputedStyle(title).color : 'none',
                    bg: comp.backgroundColor,
                    bgImg: comp.backgroundImage,
                    html: t.outerHTML.slice(0, 200)
                };
            });
        }""")
        print("Viewer-5 Bento tiles metrics:", bentoMetrics)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_metrics_check.png")
        await browser.close()

asyncio.run(run())
