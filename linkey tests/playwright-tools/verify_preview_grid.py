import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 800})
        page = await context.new_page()

        # Navigate to public preview #/preview
        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/preview", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1500)

        # Inspect DOM on public bio page
        info = await page.evaluate("""() => {
            const bioPage = document.querySelector('.bio-page');
            const desktopView = document.querySelector('.bio-page__desktop-view');
            const mobileView = document.querySelector('.bio-page__mobile-view');
            const mockup = document.querySelector('.bio-page .desktop-tablet-mockup');
            const grid = document.querySelector('.bio-page .desktop-grid-container');
            const bento = document.querySelector('.bio-page .desktop-tablet-grid');
            return {
                foundBioPage: !!bioPage,
                desktopViewVisible: desktopView ? window.getComputedStyle(desktopView).display : 'none',
                mobileViewVisible: mobileView ? window.getComputedStyle(mobileView).display : 'none',
                mockupClass: mockup ? mockup.className : 'none',
                gridFound: !!grid,
                bentoFound: !!bento,
                title: document.title
            };
        }""")
        print("Desktop Public View Info:", info)

        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/public_bio_desktop.png")
        print("Captured public_bio_desktop.png")

        # Now test Mobile Viewport (width 390px iPhone)
        await page.set_viewport_size({"width": 390, "height": 844})
        await page.wait_for_timeout(800)

        mobileInfo = await page.evaluate("""() => {
            const desktopView = document.querySelector('.bio-page__desktop-view');
            const mobileView = document.querySelector('.bio-page__mobile-view');
            return {
                desktopViewVisible: desktopView ? window.getComputedStyle(desktopView).display : 'none',
                mobileViewVisible: mobileView ? window.getComputedStyle(mobileView).display : 'none'
            };
        }""")
        print("Mobile Public View Info:", mobileInfo)

        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/public_bio_mobile.png")
        print("Captured public_bio_mobile.png")

        await browser.close()

asyncio.run(run())
