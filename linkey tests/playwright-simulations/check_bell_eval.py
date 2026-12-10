from playwright.sync_api import sync_playwright
import os

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=edge_path if os.path.exists(edge_path) else None,
        headless=True
    )
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(500)

    res = page.evaluate("""() => {
        const row = document.querySelector('.sidebar__account-row');
        const acct = document.querySelector('.sidebar__account');
        const bell = document.querySelector('.sidebar__bell');
        const rowStyle = window.getComputedStyle(row);
        const acctStyle = window.getComputedStyle(acct);
        const bellStyle = window.getComputedStyle(bell);
        return {
            rowParent: row.parentElement.outerHTML.slice(0, 150),
            rowDisplay: rowStyle.display,
            rowAlign: rowStyle.alignItems,
            rowHeight: rowStyle.height,
            acctTop: acct.getBoundingClientRect().top,
            acctHeight: acct.getBoundingClientRect().height,
            acctMarginTop: acctStyle.marginTop,
            bellTop: bell.getBoundingClientRect().top,
            bellHeight: bell.getBoundingClientRect().height,
            bellMarginTop: bellStyle.marginTop,
            bellPaddingTop: bellStyle.paddingTop,
            bellAlignSelf: bellStyle.alignSelf
        };
    }""")
    print("Computed styles:", res)
    browser.close()
