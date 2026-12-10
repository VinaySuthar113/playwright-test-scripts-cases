from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1200, 'height': 800})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    for idx in [1, 2, 3, 4, 7]:
        c = page.query_selector_all('.desktop-bento-tile')[idx]
        title = page.evaluate('el => el.getAttribute("title") || ""', c)
        arrow = c.query_selector('.desktop-bento__arrow-pill')
        dots = c.query_selector('.desktop-bento__dots')
        print(f'Card {idx} ({title}):')
        if arrow:
            print('  Arrow styles:', page.evaluate('el => ({ position: getComputedStyle(el).position, right: getComputedStyle(el).right, top: getComputedStyle(el).top, margin: getComputedStyle(el).margin })', arrow))
        if dots:
            print('  Dots styles:', page.evaluate('el => ({ position: getComputedStyle(el).position, right: getComputedStyle(el).right, top: getComputedStyle(el).top, margin: getComputedStyle(el).margin })', dots))
        parent = arrow.evaluate('el => el.parentElement.className') if arrow else None
        parent_style = arrow.evaluate('el => ({ display: getComputedStyle(el.parentElement).display, justify: getComputedStyle(el.parentElement).justifyContent, width: getComputedStyle(el.parentElement).width })') if arrow else None
        print('  Arrow parent:', parent, parent_style)
    browser.close()
