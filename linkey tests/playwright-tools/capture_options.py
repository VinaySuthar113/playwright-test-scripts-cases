import asyncio
import os
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 800})
        page = await context.new_page()
        
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        state_json = '''{
            "auth": { "signedIn": true, "provider": "local", "onboarded": true, "since": 1700000000000, "userId": "vinay-suthar", "email": "vinaysuthar@gmail.com" },
            "user": { "name": "Vinay Suthar", "handle": "vinaysuthar", "email": "vinaysuthar@gmail.com", "avatar": "assets/images/user_avatar_default.png" },
            "profile": { "title": "Vinay Suthar", "bio": "Creative Designer & Developer building modern interactive web experiences.", "theme": "bubblegum", "layout": "bento", "desktopLayout": "bento" },
            "ui": { "previewDevice": "desktop" },
            "links": [
                { "id": "1", "title": "Instagram", "url": "https://instagram.com/vinaysuthar", "active": true, "platform": "instagram" },
                { "id": "2", "title": "Portfolio", "url": "https://designer-vinay-suthar.vercel.app", "active": true, "platform": "portfolio" },
                { "id": "3", "title": "WhatsApp", "url": "https://wa.me/919920063740", "active": true, "platform": "whatsapp" },
                { "id": "4", "title": "Showreel 2026", "url": "https://youtube.com/@vinaysuthar", "active": true, "platform": "youtube" }
            ]
        }'''
        
        await page.evaluate(f'''() => {{
            localStorage.setItem("linkey.state.v1", `{state_json}`);
            if (window.Store && window.Store.load) window.Store.load();
            if (window.refresh) window.refresh();
        }}''')
        await page.wait_for_timeout(800)
        
        # Save Bento preview
        await page.screenshot(path=os.path.join(ARTIFACT_DIR, "bento_preview_full.png"))
        mockup = await page.query_selector(".desktop-tablet-mockup")
        if mockup:
            await mockup.screenshot(path=os.path.join(ARTIFACT_DIR, "bento_preview_mockup.png"))
            print("Saved bento_preview_mockup.png")
            
        # Click 3rd layout option ('grid')
        grid_btn = await page.query_selector('[data-action="set-layout"][data-layout="grid"]')
        if grid_btn:
            await grid_btn.click()
            await page.wait_for_timeout(800)
            await page.screenshot(path=os.path.join(ARTIFACT_DIR, "grid_option3_full.png"))
            mockup2 = await page.query_selector(".desktop-tablet-mockup")
            if mockup2:
                await mockup2.screenshot(path=os.path.join(ARTIFACT_DIR, "grid_option3_mockup.png"))
                print("Saved grid_option3_mockup.png")
        else:
            print("grid_btn not found")
            
        await browser.close()
        print("Finished capture!")

asyncio.run(main())
