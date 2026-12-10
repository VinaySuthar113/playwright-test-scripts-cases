import asyncio
import os
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def test_themes():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel='msedge', headless=True)
        page = await browser.new_page()
        await page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
        await page.wait_for_timeout(500)
        
        # switch to desktop preview
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn: await btn.click()
        await page.wait_for_timeout(800)
        
        for theme in ['art_gallery', 'bistro', 'aoshi', 'rave']:
            await page.evaluate(f'''() => {{
                window.Store.setTheme("{theme}");
                window.refresh();
            }}''')
            await page.wait_for_timeout(500)
            mockup = await page.query_selector('.desktop-tablet-mockup')
            if mockup:
                await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, f"theme_{theme}_mockup.png"))
                print(f"Saved theme_{theme}_mockup.png")
                
            # Inspect tile0 computed style
            info = await page.evaluate('''() => {
                const el = document.querySelector(".desktop-bento-tile--art");
                if (!el) return "NO_ART";
                const cs = window.getComputedStyle(el);
                return {
                    bgImage: cs.backgroundImage,
                    bgColor: cs.backgroundColor,
                    styleAttr: el.getAttribute("style"),
                    children: Array.from(el.children).map(c => ({
                        tag: c.tagName,
                        style: c.getAttribute("style"),
                        bg: window.getComputedStyle(c).backgroundImage,
                        bgColor: window.getComputedStyle(c).backgroundColor,
                        color: window.getComputedStyle(c).color,
                        text: c.innerText
                    }))
                };
            }''')
            print(f"Theme {theme} tile0 info:", info)
        await browser.close()

asyncio.run(test_themes())
