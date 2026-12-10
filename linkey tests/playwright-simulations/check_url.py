from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel="msedge")
    context = browser.new_context(viewport={"width": 390, "height": 844})
    page = context.new_page()
    page.goto("http://127.0.0.1:5200/#/login")
    page.wait_for_timeout(1000)
    print("Page URL after goto #/login:", page.url)
    browser.close()
