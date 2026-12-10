import time
import os
from playwright.sync_api import sync_playwright

def test_desktop_view_toggle():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        # Desktop viewport matching the user's uploaded screenshot resolution (~1280x800)
        context = browser.new_context(viewport={"width": 1280, "height": 800})
        page = context.new_page()
        
        # Navigate to public bio page /u/vinaysuthar
        url = "http://localhost:8080/#/u/vinaysuthar"
        print(f"Navigating to {url}")
        page.goto(url)
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
        
        # Screenshot 1: Desktop bio page with Links active
        screen_desktop_links = os.path.join(artifact_dir, "desktop_bio_links_view.png")
        page.screenshot(path=screen_desktop_links, full_page=True)
        print("Captured desktop bio page with Links active")
        
        # Find desktop view toggle
        toggle = page.locator(".desktop-bento__view-toggle")
        print("Desktop toggle count:", toggle.count())
        
        shop_btn = page.locator(".desktop-bento__view-tab[data-tab='shop']")
        print("Desktop Shop button count:", shop_btn.count())
        
        if shop_btn.count() > 0:
            shop_btn.first.click()
            time.sleep(1)
            
            # Screenshot 2: Desktop bio page with Shop active
            screen_desktop_shop = os.path.join(artifact_dir, "desktop_bio_shop_view.png")
            page.screenshot(path=screen_desktop_shop, full_page=True)
            print("Captured desktop bio page with Shop active")
            
            # Check products rendered in desktop grid
            prod_cards = page.locator(".desktop-bento-tile--product")
            print("Desktop shop product cards count:", prod_cards.count())
            
            buy_btn = page.locator(".desktop-product__buy-btn")
            print("Desktop product Buy buttons count:", buy_btn.count())
            
            if buy_btn.count() > 0:
                buy_btn.first.click()
                time.sleep(1)
                
                # Screenshot 3: In-page checkout modal from desktop Shop
                screen_desktop_checkout = os.path.join(artifact_dir, "desktop_bio_shop_checkout.png")
                page.screenshot(path=screen_desktop_checkout, full_page=True)
                print("Captured desktop checkout modal from shop")
                
                modal = page.locator(".modal--product-checkout")
                print("Checkout modal is visible:", modal.is_visible())

        browser.close()

if __name__ == "__main__":
    test_desktop_view_toggle()
