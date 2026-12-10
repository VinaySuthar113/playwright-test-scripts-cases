import asyncio
import os
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def test_fallback():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(600)
        
        # Clear instagram thumbnail
        await page.evaluate("""() => {
            const S = window.Store;
            const ig = S.state.links.find(l => l.platform === 'instagram' || (l.url && l.url.includes('instagram')));
            if (ig) {
                delete ig.thumbnail;
                ig.thumbnail = '';
            }
        }""")
        
        for theme in ["art_gallery", "bistro", "aoshi", "rave"]:
            await page.evaluate(f"""() => {{
                window.Store.setTheme("{theme}");
                window.refresh();
            }}""")
            await page.wait_for_timeout(500)
            mockup = await page.query_selector(".desktop-tablet-mockup")
            if mockup:
                await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, f"fallback_{theme}_mockup.png"))
                print(f"Saved fallback_{theme}_mockup.png")
                
            info = await page.evaluate("""() => {
                const tiles = Array.from(document.querySelectorAll('.desktop-bento-tile')).map(el => ({
                    cls: el.className,
                    title: el.getAttribute('title'),
                    bg: window.getComputedStyle(el).backgroundImage,
                    bgColor: window.getComputedStyle(el).backgroundColor,
                    color: window.getComputedStyle(el).color
                }));
                return tiles;
            }""")
            print(f"Theme {theme} tiles:", info)
        await browser.close()

asyncio.run(test_fallback())
