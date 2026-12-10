from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    page.locator('button[data-tab="buttons"]').click()
    page.wait_for_timeout(300)

    # Let's inspect element at (200, 110) in viewport
    el_at_pt = page.evaluate('''() => {
        const el = document.elementFromPoint(200, 110);
        return {
            tagName: el.tagName,
            className: el.className,
            outerHTML: el.outerHTML.substring(0, 150)
        };
    }''')
    print('Element at (200, 110):', el_at_pt)

    # Check button opacity and ancestors
    btn = page.locator('button[data-tab="buttons"]').first
    ancestors = page.evaluate('''(el) => {
        let cur = el;
        const res = [];
        while (cur && cur !== document.body) {
            const s = window.getComputedStyle(cur);
            res.push({
                tag: cur.tagName,
                cls: cur.className,
                opacity: s.opacity,
                bg: s.backgroundColor,
                filter: s.filter,
                mixBlend: s.mixBlendMode
            });
            cur = cur.parentElement;
        }
        return res;
    }''', btn.element_handle())
    print('Ancestors:')
    for a in ancestors:
        print(' ', a)

    browser.close()
