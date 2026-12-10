import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Use domcontentloaded for instant navigation without waiting on long-polling assets
        await page.goto("http://localhost:3000/#/shop", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)
        
        # 1. Click "+ Add" to open the choice modal
        await page.click('button[data-action="open-shop-add-modal"]')
        await page.wait_for_timeout(600)
        
        # 2. Paste a Gumroad product link into the search/paste bar
        paste_input = page.locator('#shop-choice-paste-input')
        gumroad_url = 'https://vinaysuthar.gumroad.com/l/creative-design-system-2026'
        await paste_input.fill(gumroad_url)
        await page.wait_for_timeout(1000)
        
        # 3. Take screenshot of Shop page showing auto-extracted product!
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_product_auto_extracted.png")
        print("Captured shop_product_auto_extracted.png")
        
        # 4. Now test the Product tab search bar auto-import
        await page.click('button[data-action="set-shop-tab"][data-tab="product"]')
        await page.wait_for_timeout(600)
        
        main_input = page.locator('#shop-main-search-input')
        etsy_url = 'https://www.etsy.com/listing/987654321/handcrafted-ceramic-art-vase'
        await main_input.fill(etsy_url)
        await page.wait_for_timeout(1000)
        
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_second_product_extracted.png")
        print("Captured shop_second_product_extracted.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
