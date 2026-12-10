from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='domcontentloaded')
    page.wait_for_timeout(400)

    # Click on header tab
    page.locator('.customize-subnav button[data-tab="header"]').click()
    page.wait_for_timeout(400)

    # Click on "Verified" badge button
    verif_btn = page.locator('button[data-action="set-avatar-badge"][data-badge="verified"]')
    if verif_btn.count() > 0:
        verif_btn.click()
        page.wait_for_timeout(400)
        print("Clicked Verified badge button!")
    else:
        print("Could not find verified badge button!")

    # Check phone avatar HTML and bounding box
    avatar = page.locator('.phone__avatar').first
    avatar_html = avatar.inner_html()
    print("Avatar inner HTML:", avatar_html)

    badge = page.locator('.phone__avatar .avatar-badge')
    print("Badge count inside avatar:", badge.count())
    if badge.count() > 0:
        cs = page.evaluate('''(el) => {
            const s = window.getComputedStyle(el);
            const r = el.getBoundingClientRect();
            return {
                display: s.display,
                visibility: s.visibility,
                opacity: s.opacity,
                position: s.position,
                rect: { x: r.x, y: r.y, width: r.width, height: r.height }
            };
        }''', badge.first.element_handle())
        print("Badge computed style & rect:", cs)

    # Take screenshot of phone header
    phone_head = page.locator('.phone__header, .phone__avatar').first
    phone_head.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/inspect_badge_bug.png")
    print("Saved inspect_badge_bug.png")

    browser.close()
