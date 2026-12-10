from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    cards = page.query_selector_all('.desktop-bento-tile')
    for idx, c in enumerate(cards):
        title = page.evaluate('el => el.getAttribute("title") || ""', c)
        arrow = c.query_selector('.desktop-bento__arrow-pill')
        dots = c.query_selector('.desktop-bento__dots')
        c_box = c.bounding_box()
        a_box = arrow.bounding_box() if arrow else None
        d_box = dots.bounding_box() if dots else None
        
        c_right = c_box['x'] + c_box['width']
        a_dist_right = (c_right - (a_box['x'] + a_box['width'])) if a_box else None
        d_dist_right = (c_right - (d_box['x'] + d_box['width'])) if d_box else None
        print(f'{idx}: {title!r:32} | c_w={c_box["width"]:5.1f} | arrow_dist_right={a_dist_right} | dots_dist_right={d_dist_right}')
    browser.close()
