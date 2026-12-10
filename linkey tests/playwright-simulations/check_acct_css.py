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
        const acct = document.querySelector('.sidebar__account');
        const st = window.getComputedStyle(acct);
        return {
            position: st.position,
            top: st.top,
            transform: st.transform,
            margin: st.margin,
            padding: st.padding
        };
    }""")
    print("Account styles:", res)
    browser.close()
