from playwright.sync_api import sync_playwright

for layout in ['bento', 'grid', 'custom']:
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page(viewport={'width': 390, 'height': 844})
        page.goto('http://localhost:8080/#/u/vinaysuthar')
        page.wait_for_timeout(500)
        page.evaluate('(l) => { document.querySelector(".bio-page__links").setAttribute("data-layout", l); document.querySelector(".bio-page").setAttribute("data-layout", l); }', layout)
        page.wait_for_timeout(200)
        page.screenshot(path='test_mobile_public_bio_' + layout + '.png')
        browser.close()
print('Done capturing layouts!')
