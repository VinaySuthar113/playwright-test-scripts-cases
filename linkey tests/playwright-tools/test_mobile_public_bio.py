from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://localhost:8080/#/u/vinaysuthar')
    page.wait_for_timeout(1000)
    
    links_el = page.query_selector('.bio-page__links')
    if links_el:
        display = page.evaluate('el => getComputedStyle(el).display', links_el)
        data_layout = page.evaluate('el => el.getAttribute("data-layout")', links_el)
        grid_cols = page.evaluate('el => getComputedStyle(el).gridTemplateColumns', links_el)
        print('Links element:', display, 'data-layout:', data_layout, 'gridTemplateColumns:', grid_cols)
        
        cards = page.query_selector_all('.bio-link')
        for idx, c in enumerate(cards):
            box = c.bounding_box()
            cls = page.evaluate('el => el.className', c)
            style = page.evaluate('el => el.getAttribute("style")', c)
            print(f'Card {idx}: {box} | class: {cls} | style: {style}')
    else:
        print('No .bio-page__links found!')
        
    page.screenshot(path='test_mobile_public_bio.png')
    browser.close()
