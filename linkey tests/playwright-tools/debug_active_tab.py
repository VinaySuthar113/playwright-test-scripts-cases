from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    
    print('Initial active tab:')
    active = page.locator('.customize-subnav__tab--active')
    print('Active count:', active.count())
    for i in range(active.count()):
        print(f'Active {i}: {active.nth(i).inner_text().strip()}')

    print('\nClicking button[data-tab="buttons"]...')
    btn = page.locator('button[data-tab="buttons"]')
    btn.click()
    page.wait_for_timeout(300)

    print('Active after click:')
    active = page.locator('.customize-subnav__tab--active')
    print('Active count:', active.count())
    for i in range(active.count()):
        print(f'Active {i}: {active.nth(i).inner_text().strip()}')
    
    # Check bounding box of the active button
    if active.count() > 0:
        box = active.first.bounding_box()
        print('Active bounding box:', box)
        
    browser.close()
