from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/insight', wait_until='domcontentloaded')
    page.wait_for_timeout(500)
    page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/inspect_full_insight_mobile.png", full_page=True)
    browser.close()
