import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        await page.goto("http://localhost:3000/#/shop", timeout=15000)
        await page.wait_for_timeout(1500)
        
        # 1. Take screenshot of clean empty shop in Manage tab
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_clean_manage.png")
        print("Captured shop_clean_manage.png")
        
        # 2. Switch to Product tab
        await page.click('button[data-action="set-shop-tab"][data-tab="product"]')
        await page.wait_for_timeout(800)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_clean_product.png")
        print("Captured shop_clean_product.png")
        
        # 3. Open "+ Add" modal
        await page.click('button[data-action="open-shop-add-modal"]')
        await page.wait_for_timeout(800)
        
        # 4. In choice modal, click the search input
        search_input = page.locator('.shop-modal__search input')
        await search_input.click()
        await search_input.fill('My cool link')
        await page.wait_for_timeout(600)
        
        # Verify modal is STILL open and didn't close!
        modal_open = await page.locator('.shop-modal').is_visible()
        print("Modal still open after typing in search:", modal_open)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_modal_search_typed.png")
        print("Captured shop_modal_search_typed.png")
        
        # 5. Click "Product" choice
        await page.click('button[data-action="shop-choose-type"][data-type="product"]')
        await page.wait_for_timeout(800)
        
        # 6. In product picker modal, click the search input
        prod_search = page.locator('.shop-modal--product-picker .shop-modal__search input')
        await prod_search.click()
        await prod_search.fill('vintage')
        await page.wait_for_timeout(600)
        
        picker_open = await page.locator('.shop-modal--product-picker').is_visible()
        print("Picker modal still open after typing:", picker_open)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_picker_search_typed.png")
        print("Captured shop_picker_search_typed.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
