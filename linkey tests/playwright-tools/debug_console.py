from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 950})
    
    page.on("console", lambda msg: print(f"CONSOLE: {msg.type}: {msg.text}"))
    page.on("pageerror", lambda err: print(f"PAGEERROR: {err}"))

    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    page.wait_for_timeout(400)
    
    # Click Header tab
    page.locator('.customize-subnav button[data-tab="header"]').click()
    page.wait_for_timeout(300)

    # Click Bottom pos
    page.locator('button[data-action="set-social-pos"][data-pos="bottom"]').click()
    page.wait_for_timeout(300)

    # Change background color via swatch
    swatch = page.locator('.color-picker-row[data-action="set-color-social-bg"] .color-picker-native-swatch')
    swatch.fill("#4f46e5")
    page.wait_for_timeout(400)

    browser.close()
