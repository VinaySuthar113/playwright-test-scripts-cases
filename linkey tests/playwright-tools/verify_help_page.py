import time
import os
from playwright.sync_api import sync_playwright

def test_help_page():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1280, "height": 900})
        page = context.new_page()
        
        # Navigate to help page
        url = "http://localhost:8080/#/help"
        print(f"Navigating to {url}")
        page.goto(url)
        page.wait_for_load_state("networkidle")
        time.sleep(2)
        
        artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
        screen_help = os.path.join(artifact_dir, "help_support_page_overview.png")
        page.screenshot(path=screen_help, full_page=True)
        print("Captured help page overview screenshot")
        
        # Test clicking an FAQ item to expand it
        faq_btn = page.locator(".help-faq-question").first
        if faq_btn.is_visible():
            faq_btn.click()
            time.sleep(1)
            screen_faq_open = os.path.join(artifact_dir, "help_support_faq_expanded.png")
            page.screenshot(path=screen_faq_open, full_page=True)
            print("Captured FAQ expanded screenshot")
            
        # Test filtering by Shop category
        shop_tab = page.locator(".help-filter-tab[data-cat='shop']")
        if shop_tab.is_visible():
            shop_tab.click()
            time.sleep(1)
            screen_shop_faqs = os.path.join(artifact_dir, "help_support_shop_faqs.png")
            page.screenshot(path=screen_shop_faqs, full_page=True)
            print("Captured Shop category FAQs screenshot")
            
        browser.close()

if __name__ == "__main__":
    test_help_page()
