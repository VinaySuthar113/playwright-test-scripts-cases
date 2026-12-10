import os, time
from playwright.sync_api import sync_playwright

artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=edge_path if os.path.exists(edge_path) else None,
        headless=True
    )
    context = browser.new_context(viewport={"width": 1440, "height": 900})
    page = context.new_page()

    # 1. Links Page Phone Mode
    print("Navigating to Links page...")
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(1000)

    page.screenshot(path=os.path.join(artifact_dir, "verify_1_links_phone.png"))
    print("Saved verify_1_links_phone.png")

    # 2. Toggle to PC Desktop Mode
    print("Switching to PC Desktop Mode...")
    pc_btn = page.locator('.preview-rail__toggle-btn[data-device="desktop"]').first
    if pc_btn.count() > 0:
        pc_btn.click()
        page.wait_for_timeout(1000)

    page.screenshot(path=os.path.join(artifact_dir, "verify_2_links_pc.png"))
    print("Saved verify_2_links_pc.png")

    # 3. Live Bio Page
    print("Navigating to Live Bio page...")
    page.goto("http://127.0.0.1:5200/#/u/username_01")
    page.wait_for_timeout(1000)
    title = page.title()
    print(f"Bio page title: {title}")
    content = page.content()
    has_redirect = "redirecting" in content.lower()
    print(f"Contains 'redirecting': {has_redirect}")

    page.screenshot(path=os.path.join(artifact_dir, "verify_3_live_bio.png"))
    print("Saved verify_3_live_bio.png")

    # 4. Customize Page
    print("Navigating to Customize page...")
    page.goto("http://127.0.0.1:5200/#/customize")
    page.wait_for_timeout(1000)

    # Click Header tab
    hdr_tab = page.locator('.customize-subnav__tab[data-tab="header"]')
    if hdr_tab.count() > 0:
        hdr_tab.click()
        page.wait_for_timeout(500)
        # Click Hero layout
        hero_btn = page.locator('.radio-card[data-layout="hero"]')
        if hero_btn.count() > 0:
            print("Clicking Hero layout...")
            hero_btn.click()
            page.wait_for_timeout(500)

    page.screenshot(path=os.path.join(artifact_dir, "verify_4_customize_hero.png"))
    print("Saved verify_4_customize_hero.png")

    # Click Undo in topbar
    undo_btn = page.locator('.customize-topbar__icon-btn[data-action="undo-changes"]')
    if undo_btn.count() > 0:
        print("Clicking Undo...")
        undo_btn.click()
        page.wait_for_timeout(500)

    # Click Save to open save modal
    save_btn = page.locator('.customize-topbar__save-btn[data-action="open-save-modal"]')
    if save_btn.count() > 0:
        print("Clicking Save to open modal...")
        save_btn.click()
        page.wait_for_timeout(500)

    page.screenshot(path=os.path.join(artifact_dir, "verify_5_customize_save_modal.png"))
    print("Saved verify_5_customize_save_modal.png")

    # Click Keep editing to close modal
    keep_btn = page.locator('.save-modal-btn--keep')
    if keep_btn.count() > 0:
        print("Clicking Keep editing...")
        keep_btn.click()
        page.wait_for_timeout(500)

    # 5. Earn Page
    print("Navigating to Earn page...")
    page.goto("http://127.0.0.1:5200/#/earn")
    page.wait_for_timeout(1000)
    page.screenshot(path=os.path.join(artifact_dir, "verify_6_earn.png"))
    print("Saved verify_6_earn.png")

    browser.close()
    print("Verification completed successfully!")
