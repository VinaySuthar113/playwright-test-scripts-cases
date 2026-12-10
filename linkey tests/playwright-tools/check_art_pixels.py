from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    for idx in [1, 2, 4]:
        c = page.query_selector_all('.desktop-bento-tile')[idx]
        title = page.evaluate('el => el.getAttribute("title") || ""', c)
        arrow = c.query_selector('.desktop-bento__arrow-pill')
        dots = c.query_selector('.desktop-bento__dots')
        act = c.query_selector('.desktop-bento__actions-top')
        print(f'{idx}: {title}')
        print('  Card box:', c.bounding_box())
        print('  Actions box:', act.bounding_box() if act else None)
        print('  Dots box:', dots.bounding_box() if dots else None)
        print('  Arrow box:', arrow.bounding_box() if arrow else None)
    browser.close()
