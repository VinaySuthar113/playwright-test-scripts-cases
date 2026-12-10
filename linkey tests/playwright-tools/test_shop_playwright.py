import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Navigate to shop page
        await page.goto("http://localhost:3000/#/shop", timeout=15000)
        await page.wait_for_timeout(1500)
        
        # Capture initial shop page with existing demo products
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_page_initial.png")
        print("Captured shop_page_initial.png")
        
        # Click "New product" button
        add_btn = page.locator('button[data-action="add-product"]').first
        await add_btn.click()
        await page.wait_for_timeout(600)
        
        # Fill in demo product
        await page.fill('#f-product-name', 'Linkey Pro Preset Pack')
        await page.fill('#f-product-price', '35')
        await page.select_option('#f-product-type', 'Digital')
        await page.wait_for_timeout(400)
        
        # Capture modal
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_modal_filled.png")
        print("Captured shop_modal_filled.png")
        
        # Submit product
        submit_btn = page.locator('button[data-action="submit-product"]')
        await submit_btn.click()
        await page.wait_for_timeout(1000)
        
        # Capture updated shop page
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_page_updated.png")
        print("Captured shop_page_updated.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
