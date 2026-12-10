from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page()
    page.on('response', lambda resp: print('HTTP', resp.status, resp.url) if resp.status >= 400 else None)
    page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
    page.evaluate('Store.signOut(); window.location.hash = "#/login";')
    page.wait_for_timeout(1000)
    browser.close()
