from playwright.sync_api import sync_playwright

edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=edge_path, headless=True)
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(1000)

    # Let's inspect all elements with data-route
    elems = page.query_selector_all("[data-route='customize']")
    print(f"Elements with data-route='customize': {len(elems)}")
    for i, el in enumerate(elems):
        tag = el.evaluate("e => e.tagName")
        cls = el.evaluate("e => e.className")
        visible = el.is_visible()
        box = el.bounding_box()
        parent_hidden = el.evaluate("e => e.closest('[hidden]') !== null")
        parent_style = el.evaluate("e => e.parentElement ? e.parentElement.getAttribute('style') : null")
        print(f"  Elem {i}: tag={tag}, class={cls}, visible={visible}, parent_hidden={parent_hidden}, parent_style={parent_style}, box={box}")

    browser.close()
