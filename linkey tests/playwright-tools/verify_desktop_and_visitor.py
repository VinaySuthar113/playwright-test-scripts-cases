from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    # Test Desktop (1200x800)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    mockup = page.query_selector('.desktop-tablet-mockup')
    grid = page.query_selector('.desktop-tablet-grid')
    print('Desktop mockup:', mockup.bounding_box() if mockup else 'None')
    print('Desktop grid:', grid.bounding_box() if grid else 'None')
    page.screenshot(path='verified_desktop_view.png')
    
    # Test visitor without login - verify back button is absent
    page_visitor = browser.new_page(viewport={'width': 390, 'height': 844})
    # evaluate clearing storage or simulate visitor
    page_visitor.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page_visitor.wait_for_timeout(500)
    # Force user signed out
    page_visitor.evaluate('() => { S.state.user = null; P.refresh ? P.refresh() : location.reload(); }')
    page_visitor.wait_for_timeout(500)
    back_btn = page_visitor.query_selector('.bio-back')
    print('Visitor .bio-back button present:', back_btn is not None)
    
    browser.close()
print('Verification script finished!')
