from playwright.sync_api import sync_playwright
import os

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    context = browser.new_context(
        viewport={"width": 390, "height": 844},
        user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1"
    )
    page = context.new_page()
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', wait_until='networkidle')
    page.wait_for_timeout(1000)

    screenshot_path = os.path.abspath("test_mobile_fixed.png")
    page.screenshot(path=screenshot_path, full_page=True)
    print("Mobile screenshot saved to:", screenshot_path)

    links = page.query_selector_all(".bio-link")
    print(f"Found {len(links)} bio links on page.")

    double_icon_count = 0
    for idx, link in enumerate(links):
        thumb = link.query_selector(".tile__thumb")
        glyph = link.query_selector(".tile__glyph")

        thumb_vis = False
        glyph_vis = False

        if thumb:
            thumb_vis = thumb.is_visible()
        if glyph:
            glyph_vis = glyph.is_visible()

        if thumb_vis and glyph_vis:
            double_icon_count += 1
            print(f"WARNING: Link {idx} has both thumb and glyph visible!")

    print(f"Double icon count: {double_icon_count}")

    # Inspect Form Card
    form_card = page.query_selector(".tile--k-form, .bio-form")
    if form_card:
        print("Form card detected. Bounding box:", form_card.bounding_box())

    browser.close()
