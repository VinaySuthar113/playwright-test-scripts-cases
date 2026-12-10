import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        await page.goto("http://localhost:3000/#/shop", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)
        
        # 1. Click "+ Add" to open the choice modal
        await page.click('button[data-action="open-shop-add-modal"]')
        await page.wait_for_timeout(600)
        
        # 2. Paste a Gumroad product link
        paste_input = page.locator('#shop-choice-paste-input')
        gumroad_url = 'https://vinaysuthar.gumroad.com/l/pro-minimal-ui-kit'
        await paste_input.fill(gumroad_url)
        await page.wait_for_timeout(1000)
        
        # 3. Check currency selector in Review Product modal and change to INR
        await page.wait_for_selector("#f-product-currency", timeout=5000)
        await page.select_option("#f-product-currency", "INR")
        await page.fill('#f-product-price', '1499')
        await page.wait_for_timeout(500)
        
        # Capture currency review screenshot
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_currency_review.png")
        print("Captured shop_currency_review.png")
        
        # 4. Click "Add product" button
        add_product_btn = page.locator('button[data-action="save-edit-product"]')
        await add_product_btn.click()
        await page.wait_for_timeout(1200)
        
        # 5. Capture Shop storefront showing ₹1,499.00 and Buy button
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_product_added_inr.png")
        print("Captured shop_product_added_inr.png")
        
        # 6. Click the direct "Buy" button on the product card
        buy_btn = page.locator('button[data-action="open-product-checkout"]').first
        await buy_btn.click()
        await page.wait_for_timeout(800)
        
        # 7. Check In-Page Direct Checkout Modal
        await page.wait_for_selector('.checkout-modal-container', timeout=5000)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_inpage_checkout_modal.png")
        print("Captured shop_inpage_checkout_modal.png")
        
        # 8. Complete purchase via Linkey on-page checkout
        await page.fill('#checkout-email', 'customer@example.com')
        await page.click('button[data-action="complete-checkout-demo"]')
        await page.wait_for_timeout(1200)
        
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_checkout_completed.png")
        print("Captured shop_checkout_completed.png")
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
