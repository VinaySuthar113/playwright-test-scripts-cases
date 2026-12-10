from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1280, 'height': 900})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='domcontentloaded')
    page.wait_for_timeout(400)

    # Click on header tab
    page.locator('.customize-subnav button[data-tab="header"]').click()
    page.wait_for_timeout(400)

    # Click Verified badge
    page.locator('button[data-action="set-avatar-badge"][data-badge="verified"]').click()
    page.wait_for_timeout(400)

    avatar = page.locator('.phone__avatar').first
    avatar_box = avatar.bounding_box()
    print("Desktop Avatar bounding box:", avatar_box)

    badge = page.locator('.phone__avatar .avatar-badge').first
    badge_box = badge.bounding_box()
    print("Desktop Badge bounding box:", badge_box)

    # Computed styles of avatar and badge
    info = page.evaluate('''(el) => {
        const s = window.getComputedStyle(el);
        const p = window.getComputedStyle(el.parentElement);
        return {
            badge: {
                display: s.display,
                position: s.position,
                right: s.right,
                bottom: s.bottom,
                width: s.width,
                height: s.height,
                zIndex: s.zIndex
            },
            parentAvatar: {
                position: p.position,
                overflow: p.overflow,
                borderRadius: p.borderRadius,
                width: p.width,
                height: p.height
            }
        };
    }''', badge.element_handle())
    print("Style info:", info)

    avatar.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/inspect_desktop_avatar_badge.png")
    print("Avatar screenshot saved!")

    browser.close()
