with open('assets/css/app.css', 'r', encoding='utf-8') as f:
    text = f.read()

import re
matches = [m.start() for m in re.finditer(r'210.*216.*225|d2d8e1|D2D8E1', text, re.IGNORECASE)]
print('Matches in css:', len(matches))

# Let's check which CSS rule sets backgroundColor on this element
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    page.locator('.customize-subnav button[data-tab="buttons"]').click()
    page.wait_for_timeout(200)

    btn = page.locator('.customize-subnav button[data-tab="buttons"]').first
    rule_info = page.evaluate('''(el) => {
        const matched = [];
        for (const sheet of document.styleSheets) {
            try {
                for (const r of sheet.cssRules) {
                    if (r.selectorText && el.matches(r.selectorText)) {
                        if (r.style && (r.style.backgroundColor || r.style.background)) {
                            matched.push({
                                sel: r.selectorText,
                                bg: r.style.backgroundColor || r.style.background,
                                cssText: r.cssText
                            });
                        }
                    }
                }
            } catch(e) {}
        }
        return matched;
    }''', btn.element_handle())
    print('All matched bg rules:')
    for r in rule_info:
        print('Selector:', r['sel'])
        print('  BG:', r['bg'])
        print('  Text:', r['cssText'][:120])
    browser.close()
