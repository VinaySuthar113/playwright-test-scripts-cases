import asyncio
import os
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def capture_dojo():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(600)
            
        await page.evaluate("""() => {
            window.Store.setTheme("dojo");
            window.refresh();
        }""")
        await page.wait_for_timeout(500)
        
        mockup = await page.query_selector(".desktop-tablet-mockup")
        if mockup:
            await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, "theme_dojo_mockup.png"))
            print("Saved theme_dojo_mockup.png")
            
        for t in ["aesthetic", "gameboy", "checkmate"]:
            await page.evaluate(f"""() => {{
                window.Store.setTheme("{t}");
                window.refresh();
            }}""")
            await page.wait_for_timeout(400)
            mockup = await page.query_selector(".desktop-tablet-mockup")
            if mockup:
                await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, f"theme_{t}_mockup.png"))
                print(f"Saved theme_{t}_mockup.png")
                
        await browser.close()

asyncio.run(capture_dojo())
