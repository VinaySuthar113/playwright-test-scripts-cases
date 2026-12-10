from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 460, 'height': 900})
    page.goto('http://localhost:8080/#/u/vinaysuthar')
    page.wait_for_timeout(500)
    page.evaluate('''() => {
        const el = document.querySelector('.bio-page__links');
        el.setAttribute('data-layout', 'bento');
        document.querySelector('.bio-page').setAttribute('data-layout', 'bento');
    }''')
    page.wait_for_timeout(300)
    
    cols = page.evaluate('() => getComputedStyle(document.querySelector(".bio-page__links")).gridTemplateColumns')
    print('Grid cols:', cols)
    cards = page.query_selector_all('.bio-link')
    for i, c in enumerate(cards[:7]):
        b = c.bounding_box()
        t = c.inner_text().replace('\n', ' ')[:40]
        cls = c.get_attribute('class')
        print(f'{i}: {b} -> {t} [class: {cls}]')
    page.screenshot(path='test_bento_repro.png')
    browser.close()
