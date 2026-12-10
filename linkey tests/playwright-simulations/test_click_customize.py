import time
from playwright.sync_api import sync_playwright

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=edge_path, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})

    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("console", lambda msg: print(f"[CONSOLE {msg.type}] {msg.text}"))

    page.goto("http://127.0.0.1:5200/#/links")
    time.sleep(1)

    # Click on caret to expand My Links
    caret = page.query_selector('[data-expand="my-links"] .nav__caret')
    if caret:
        caret.click()
        time.sleep(0.5)

    # Find the Customize button
    cust_btn = page.query_selector('button[data-route="customize"]')
    print(f"Customize button found: {cust_btn is not None}")
    if cust_btn:
        print(f"Customize button text: {cust_btn.inner_text()}")
        print(f"Customize button is visible: {cust_btn.is_visible()}")
        cust_btn.click()
        time.sleep(1)

    current_hash = page.evaluate("() => window.location.hash")
    print(f"Current URL hash after clicking Customize: {current_hash}")
    print(f"Any errors: {errors}")

    # Check if customize view rendered
    main_col = page.query_selector('.main--customize')
    print(f".main--customize present: {main_col is not None}")
    page.screenshot(path="scratch/after_click_customize.png")

    browser.close()
