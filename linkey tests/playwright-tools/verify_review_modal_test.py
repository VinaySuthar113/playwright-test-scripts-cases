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
        
        # 3. Capture Review Product modal (must show auto-extracted details before adding!)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_review_modal_opened.png")
        print("Captured shop_review_modal_opened.png")
        
        # 4. Modify price in review modal to $49.00
        await page.fill('#f-product-price', '49')
        await page.wait_for_timeout(400)
        
        # 5. Click "Add product" button
        add_product_btn = page.locator('button[data-action="save-edit-product"]')
        await add_product_btn.click()
        await page.wait_for_timeout(1200)
        
        # 6. Capture Shop storefront showing EXACTLY 1 single item with price $49!
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/shop_single_product_reviewed.png")
        print("Captured shop_single_product_reviewed.png")
        
        # Count shop items on page
        item_count = await page.locator('.shop-cards-list .shop-card').count()
        print("Total shop items present:", item_count)
        
        await browser.close()

if __name__ == "__main__":
    asyncio.run(main())
