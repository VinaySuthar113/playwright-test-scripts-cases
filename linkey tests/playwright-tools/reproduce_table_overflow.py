from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/insight', wait_until='domcontentloaded')
    page.wait_for_timeout(500)

    # Screenshot the full page or the card
    card = page.locator('.card:has(.table)').first
    if card.count() > 0:
        card.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/inspect_table_mobile_390.png")
        print("Card screenshot saved!")

        # Also get bounding boxes
        card_box = card.bounding_box()
        table = card.locator('.table').first
        table_box = table.bounding_box()
        print(f"Card bounding box: {card_box}")
        print(f"Table bounding box: {table_box}")
        print(f"Overflow width: {table_box['width'] - card_box['width']}px")
    else:
        print("No card with .table found!")
        page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/inspect_insight_page_fallback.png")

    browser.close()
