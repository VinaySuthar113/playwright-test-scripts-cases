from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    
    page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
    page.evaluate('Store.signOut(); window.location.hash = "#/login";')
    page.wait_for_timeout(1000)
    
    # Click tile to enlarge (with force=True to bypass RAF animation motion)
    tile = page.locator('.item__image').first
    tile.click(force=True)
    page.wait_for_timeout(800)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_03_enlarged.png')
    
    # Press Escape to close
    page.keyboard.press('Escape')
    page.wait_for_timeout(800)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_04_closed.png')
    
    # Check signup page too
    page.goto('http://127.0.0.1:5200/#/signup', wait_until='networkidle')
    page.wait_for_timeout(1000)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_05_signup.png')
    
    browser.close()
    print('All Dome tests completed successfully!')
