import time
import os
from playwright.sync_api import sync_playwright

def test_view_toggle():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        page = context.new_page()
        
        # Navigate to app
        url = "http://localhost:8080/#/links"
        print(f"Navigating to {url}")
        page.goto(url)
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        # Take screenshot of phone preview with Links tab active
        artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
        screen_links = os.path.join(artifact_dir, "view_toggle_links_active.png")
        page.screenshot(path=screen_links, full_page=True)
        print("Captured links active screenshot")

        # Check if the view toggle is visible in the phone preview
        toggle = page.locator(".phone__view-toggle")
        print("Toggle count:", toggle.count())
        
        # Click on Shop tab in phone preview
        shop_tab = page.locator(".phone__view-tab[data-tab='shop']")
        print("Shop tab count:", shop_tab.count())
        if shop_tab.count() > 0:
            shop_tab.first.click()
            time.sleep(1)
            
            screen_shop = os.path.join(artifact_dir, "view_toggle_shop_active.png")
            page.screenshot(path=screen_shop, full_page=True)
            print("Captured shop active screenshot")
            
            # Check products in shop cards
            prod_cards = page.locator(".phone__product-card")
            print("Phone shop product cards count:", prod_cards.count())
            
            # Click Buy button on the product card
            buy_btn = page.locator(".phone__product-buy")
            print("Buy button count:", buy_btn.count())
            if buy_btn.count() > 0:
                buy_btn.first.click()
                time.sleep(1)
                
                screen_checkout = os.path.join(artifact_dir, "view_toggle_shop_checkout.png")
                page.screenshot(path=screen_checkout, full_page=True)
                print("Captured shop checkout modal from toggle screenshot")
                
                # Check modal visibility
                modal = page.locator(".modal--product-checkout")
                print("Checkout modal visible:", modal.is_visible())
        
        browser.close()

if __name__ == "__main__":
    test_view_toggle()
