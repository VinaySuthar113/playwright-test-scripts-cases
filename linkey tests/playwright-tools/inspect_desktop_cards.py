from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    cards = page.query_selector_all('.desktop-bento-tile')
    print('Found desktop bento cards:', len(cards))
    for idx, c in enumerate(cards):
        box = c.bounding_box()
        cls = page.evaluate('el => el.className', c)
        actions = c.query_selector('.desktop-bento__actions-top')
        dots = c.query_selector('.desktop-bento__dots')
        arrow = c.query_selector('.desktop-bento__arrow-pill')
        dots_box = dots.bounding_box() if dots else None
        arrow_box = arrow.bounding_box() if arrow else None
        actions_box = actions.bounding_box() if actions else None
        title = page.evaluate('el => el.getAttribute("title") || ""', c)
        print(f'Card {idx} ({title}): box_x={box["x"]}, box_w={box["width"]} | dots_x={dots_box["x"] if dots_box else None} | arrow_x={arrow_box["x"] if arrow_box else None}')
    browser.close()
