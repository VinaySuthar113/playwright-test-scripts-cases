import asyncio
import os
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def toggle_desktop():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 800})
        page = await context.new_page()
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        # Click desktop toggle button: button[data-action="set-preview-device"][data-device="desktop"]
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(800)
            print("Toggled desktop mode! Checking layout buttons...")
            
            # Screenshot Bento in desktop mode
            mockup = await page.query_selector('.desktop-tablet-mockup')
            if mockup:
                await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, "bento_option2_mockup.png"))
                print("Saved bento_option2_mockup.png")
            
            # Check layout buttons
            opts = await page.query_selector_all('[data-action="set-layout"]')
            print(f"Layout options found: {len(opts)}")
            for opt in opts:
                dl = await opt.get_attribute("data-layout")
                txt = (await opt.inner_text()).strip()
                print("Layout button:", dl, txt)
                
            # Click 3rd layout option ('grid')
            grid_btn = await page.query_selector('[data-action="set-layout"][data-layout="grid"]')
            if grid_btn:
                await grid_btn.click()
                await page.wait_for_timeout(800)
                await page.screenshot(path=os.path.join(ARTIFACT_DIR, "grid_option3_fullpage.png"))
                mockup2 = await page.query_selector('.desktop-tablet-mockup')
                if mockup2:
                    await mockup2.screenshot(path=os.path.join(ARTIFACT_DIR, "grid_option3_mockup.png"))
                    print("Saved grid_option3_mockup.png!")
            else:
                print("Grid button not found!")
        else:
            print("Desktop toggle button not found")
            
        await browser.close()

asyncio.run(toggle_desktop())
