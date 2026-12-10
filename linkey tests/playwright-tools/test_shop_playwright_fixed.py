import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Navigate to shop page
        await page.goto("http://localhost:3000/#/shop", timeout=15000)
        await page.wait_for_timeout(1500)
        
        # 1. Capture Manage view
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_manage_tab.png")
        print("Captured shop_manage_tab.png")
        
        # 2. Click "+ Add" button (data-action="open-shop-add-modal")
        add_btn = page.locator('button[data-action="open-shop-add-modal"]')
        await add_btn.click()
        await page.wait_for_timeout(800)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_modal_choice.png")
        print("Captured shop_modal_choice.png")
        
        # 3. Choose "Product"
        prod_choice = page.locator('button[data-action="shop-choose-type"][data-type="product"]')
        await prod_choice.click()
        await page.wait_for_timeout(800)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_modal_picker.png")
        print("Captured shop_modal_picker.png")
        
        # 4. Click "+ Add" inside the product tile
        select_prod = page.locator('button[data-action="shop-select-product"]').first
        if await select_prod.count() > 0:
            await select_prod.click()
            await page.wait_for_timeout(500)
            await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_modal_selected.png")
            print("Captured shop_modal_selected.png")
            
            # Click "Done"
            done_btn = page.locator('button[data-action="shop-add-product-done"]')
            await done_btn.click()
            await page.wait_for_timeout(800)
            
        # 5. Switch to "Product" tab in the topbar
        prod_tab = page.locator('button[data-action="set-shop-tab"][data-tab="product"]')
        await prod_tab.click()
        await page.wait_for_timeout(1000)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_product_tab.png")
        print("Captured shop_product_tab.png")
        
        # 6. Toggle "Public your shop" switch
        manage_tab = page.locator('button[data-action="set-shop-tab"][data-tab="manage"]')
        await manage_tab.click()
        await page.wait_for_timeout(500)
        
        toggle_switch = page.locator('button[data-action="toggle-shop-public"]')
        await toggle_switch.click()
        await page.wait_for_timeout(800)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_public_toggled.png")
        print("Captured shop_public_toggled.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
