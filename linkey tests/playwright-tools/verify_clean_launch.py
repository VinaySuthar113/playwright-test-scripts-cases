import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Navigate to local linkey
        await page.goto("http://localhost:3000/#/links", timeout=15000)
        await page.wait_for_timeout(2000)
        
        # Take screenshot of clean links page
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/clean_launch_links_page.png")
        print("Captured clean_launch_links_page.png")
        
        # Navigate to audience
        await page.goto("http://localhost:3000/#/audience", timeout=15000)
        await page.wait_for_timeout(1500)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/clean_launch_audience_page.png")
        print("Captured clean_launch_audience_page.png")
        
        # Navigate to customize
        await page.goto("http://localhost:3000/#/customize", timeout=15000)
        await page.wait_for_timeout(1500)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/clean_launch_customize_page.png")
        print("Captured clean_launch_customize_page.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
