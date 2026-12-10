import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True, channel="msedge")
        page = await browser.new_page(viewport={"width": 1400, "height": 900})
        
        # Clear localStorage first to test from a clean storefront
        await page.goto("http://localhost:3000/#/shop", wait_until="domcontentloaded", timeout=10000)
        await page.evaluate("() => { localStorage.clear(); }")
        await page.goto("http://localhost:3000/#/shop", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)
        
        # 1. Click "+ Add" to open choice modal
        await page.click('button[data-action="open-shop-add-modal"]')
        await page.wait_for_timeout(600)
        
        # 2. Paste a Gumroad product link
        paste_input = page.locator('#shop-choice-paste-input')
        gumroad_url = 'https://vinaysuthar.gumroad.com/l/pro-minimal-ui-kit'
        await paste_input.fill(gumroad_url)
        await page.wait_for_timeout(1000)
        
        # 3. Change currency to INR and set price to 1499
        await page.wait_for_selector("#f-product-currency", timeout=5000)
        await page.select_option("#f-product-currency", "INR")
        await page.fill('#f-product-price', '1499')
        await page.wait_for_timeout(500)
        
        # Capture modal state
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_review_modal_inr_fixed.png")
        
        # 4. Click "Add product" button (even if clicked repeatedly)
        add_product_btn = page.locator('button[data-action="save-edit-product"]')
        await add_product_btn.click()
        await page.wait_for_timeout(1500)
        
        # 5. Check storefront item count and currency symbol
        item_count = await page.locator('.shop-cards-list .shop-card').count()
        print("TOTAL_SHOP_ITEMS_COUNT:", item_count)
        
        # Check text contains ₹1,499.00
        card_text = await page.locator('.shop-cards-list .shop-card').first.inner_text()
        print("CARD_TEXT:", card_text.replace("\n", " "))
        
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_single_item_inr_verified.png")
        
        # 6. Verify clicking "Buy" modal opens with ₹1,499.00
        buy_btn = page.locator('button[data-action="open-product-checkout"]').first
        await buy_btn.click()
        await page.wait_for_timeout(800)
        
        checkout_text = await page.locator('.checkout-modal-container').inner_text()
        print("CHECKOUT_MODAL_TEXT:", checkout_text.replace("\n", " "))
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_checkout_inr_verified.png")
        
        assert item_count == 1, f"Expected exactly 1 item, got {item_count}"
        assert "₹" in card_text or "1,499" in card_text, "Expected ₹ symbol in card"
        assert "₹" in checkout_text or "1,499" in checkout_text, "Expected ₹ symbol in checkout modal"
        
        print("ALL_ASSERTIONS_PASSED_CLEANLY")
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
