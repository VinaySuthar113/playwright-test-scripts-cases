import os
import time
from playwright.sync_api import sync_playwright

artifacts_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=edge_path, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_selector(".link-card", timeout=5000)

    # Click the clicks button to open data drawer
    clicks_btn = page.query_selector('[data-action="toggle-card-drawer"][data-type="data"]')
    if clicks_btn:
        clicks_btn.click()
        time.sleep(0.8)
        # Screenshot the drawer
        drawer = page.query_selector('.card-drawer')
        if drawer:
            drawer.screenshot(path=os.path.join(artifacts_dir, "verify_insights_tab_fixed.png"))
            print("Successfully captured fixed Insights tab in card-drawer!")
        else:
            page.screenshot(path=os.path.join(artifacts_dir, "verify_insights_tab_fixed.png"))
            print("Captured full page with data drawer")
    else:
        print("Could not find data clicks button")
    browser.close()
