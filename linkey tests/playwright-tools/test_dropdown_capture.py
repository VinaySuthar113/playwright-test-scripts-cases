from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1366, 'height': 768})
    page.goto('http://localhost:8080/#/help')
    page.wait_for_timeout(1000)
    user_btn = page.query_selector('[data-action="toggle-profile-menu"]')
    if user_btn:
        user_btn.click()
        page.wait_for_timeout(400)
    card = page.query_selector('.profile-dropdown-card')
    print('Card box at 768h:', card.bounding_box() if card else None)
    
    # Check if anything is clipped or if scroll is needed
    scrollHeight = page.evaluate('el => el.scrollHeight', card)
    clientHeight = page.evaluate('el => el.clientHeight', card)
    print('scrollHeight:', scrollHeight, 'clientHeight:', clientHeight)
    
    page.screenshot(path='test_dropdown_768.png')
    browser.close()
