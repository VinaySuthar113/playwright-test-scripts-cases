from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    page.locator('button[data-tab="buttons"]').click()
    page.wait_for_timeout(300)

    # Screenshot just the subnav element!
    subnav = page.locator('.customize-subnav').first
    subnav.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/subnav_debug.png")
    print("Subnav screenshot captured.")
    browser.close()
