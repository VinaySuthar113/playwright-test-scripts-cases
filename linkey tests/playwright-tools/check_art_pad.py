from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    cards = page.query_selector_all('.desktop-bento-tile--art')
    for idx, c in enumerate(cards):
        pad_r = page.evaluate('el => getComputedStyle(el).paddingRight', c)
        act = c.query_selector('.desktop-bento__actions-top')
        act_box = act.bounding_box() if act else None
        act_w = page.evaluate('el => getComputedStyle(el).width', act) if act else None
        c_box = c.bounding_box()
        print(f'Art card {idx}: pad_r={pad_r}, card_w={c_box["width"]}, act_box={act_box}, act_w={act_w}')
    browser.close()
