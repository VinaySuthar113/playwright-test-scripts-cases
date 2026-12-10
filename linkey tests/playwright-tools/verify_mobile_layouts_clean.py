from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    for layout in ['bento', 'grid', 'custom']:
        page.evaluate('(l) => { const el = document.querySelector(".bio-page__links"); if (el) el.setAttribute("data-layout", l); }', layout)
        page.wait_for_timeout(100)
        cards = page.query_selector_all('.bio-link')
        print(f'Layout {layout}:')
        for i in range(min(4, len(cards))):
            box = cards[i].bounding_box()
            print(f'  Card {i}: x={box["x"]}, width={box["width"]}, height={box["height"]}')
    page.screenshot(path='test_mobile_public_bio_bento.png')
    browser.close()
print('Done!')
