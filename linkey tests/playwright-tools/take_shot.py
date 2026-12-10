from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page(viewport={'width': 1366, 'height': 850})
    page.goto('http://127.0.0.1:5200/#/links')
    time.sleep(2)
    # Click desktop preview toggle button
    btn = page.query_selector('[data-action="preview-device"][data-device="desktop"]')
    if not btn:
        btn = page.query_selector('button:has(svg.lucide-laptop), button:has(svg.lucide-monitor), [data-device="desktop"]')
    if btn:
        btn.click()
        time.sleep(1)
    page.screenshot(path='tools/test_preview_option3.png')
    
    # Also screenshot the mockup specifically if present
    mockup = page.query_selector('.desktop-tablet-mockup')
    if mockup:
        mockup.screenshot(path='tools/test_mockup_option3.png')
        print('Mockup element screenshot saved!')
    browser.close()
    print('Done!')
