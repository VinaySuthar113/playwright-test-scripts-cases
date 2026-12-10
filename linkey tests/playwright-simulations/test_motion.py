from playwright.sync_api import sync_playwright
import time

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
    page.evaluate('Store.signOut(); window.location.hash = "#/login";')
    page.wait_for_timeout(600)
    
    # Frame 0s
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\motion_frame_0s.png')
    
    # Wait 1.5s
    page.wait_for_timeout(1500)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\motion_frame_1_5s.png')
    
    # Wait another 1.5s
    page.wait_for_timeout(1500)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\motion_frame_3_0s.png')
    
    # Also test signup page
    page.goto('http://127.0.0.1:5200/#/signup', wait_until='networkidle')
    page.wait_for_timeout(600)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\signup_frame.png')
    
    browser.close()
print('All motion frames captured successfully!')
