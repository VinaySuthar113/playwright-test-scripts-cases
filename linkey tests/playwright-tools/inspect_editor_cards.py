from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/links', timeout=10000)
    page.wait_for_timeout(1000)
    cards = page.query_selector_all('.desktop-bento-tile')
    print('Cards in editor desktop mode:', len(cards))
    for idx, c in enumerate(cards):
        box = c.bounding_box()
        title = page.evaluate('el => el.getAttribute("title") || ""', c)
        arrow = c.query_selector('.desktop-bento__arrow-pill')
        dots = c.query_selector('.desktop-bento__dots')
        a_rel = (arrow.bounding_box()['x'] - box['x']) if arrow else None
        d_rel = (dots.bounding_box()['x'] - box['x']) if dots else None
        print(f'{idx}: {title} | card_w={box["width"]} | arrow_rel={a_rel} | dots_rel={d_rel}')
    browser.close()
