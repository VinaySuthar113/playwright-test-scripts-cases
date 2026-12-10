import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Navigate to local linkey preview with sakura theme
        await page.goto("http://localhost:3000/#/customize", timeout=15000)
        await page.wait_for_timeout(1500)
        
        # Switch to Desktop view
        desktop_toggle = page.locator('button[data-action="set-preview-device"][data-device="desktop"]')
        if await desktop_toggle.count() > 0:
            await desktop_toggle.click()
            await page.wait_for_timeout(800)
            
        # Select Sakura theme
        sakura_btn = page.locator('[data-theme-key="sakura"]')
        if await sakura_btn.count() > 0:
            await sakura_btn.click()
            await page.wait_for_timeout(1000)
            
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/sakura_icons_verified.png")
        print("Captured sakura_icons_verified.png")
        
        # Select Dark Ember
        ember_btn = page.locator('[data-theme-key="dark_ember"]')
        if await ember_btn.count() > 0:
            await ember_btn.click()
            await page.wait_for_timeout(800)
            await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/dark_ember_icons_verified.png")
            print("Captured dark_ember_icons_verified.png")
            
        # Select Hadalpelagic
        hadal_btn = page.locator('[data-theme-key="hadalpelagic"]')
        if await hadal_btn.count() > 0:
            await hadal_btn.click()
            await page.wait_for_timeout(800)
            await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/hadal_icons_verified.png")
            print("Captured hadal_icons_verified.png")
            
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
