import os
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='domcontentloaded')
    page.wait_for_timeout(1000)

    # 1. Click Buttons tab
    page.click("button[data-tab='buttons']")
    page.wait_for_timeout(500)

    # 2. Check each button shape click
    for shape in ['square', 'round', 'rounder', 'full', 'custom']:
        page.click(f"button[data-shape='{shape}']")
        page.wait_for_timeout(300)

        # Check is-selected class on card
        selected_shape = page.evaluate("() => { const s = document.querySelector('.button-shape-card.is-selected'); return s ? s.dataset.shape : 'none'; }")
        
        # Check computed border-radius on phone__link
        phone_link_rad = page.evaluate("() => { const l = document.querySelector('.phone__link'); return l ? window.getComputedStyle(l).borderRadius : 'none'; }")

        # Check Store state
        store_state = page.evaluate("() => ({ btnShape: window.Store.state.profile.btnShape, btnRadius: window.Store.state.profile.btnRadius, customRadius: window.Store.state.profile.customRadius, styleBtnShape: window.Store.style().btnShape, styleRadius: window.Store.style().btnRadius, styleCustom: window.Store.style().customRadius })")

        print(f"Clicked {shape:7} -> Selected UI: {selected_shape:7} | Computed Radius: {phone_link_rad:8} | Store: {store_state}")

    # 3. Test typing into custom radius input
    page.click("button[data-shape='custom']")
    page.wait_for_timeout(300)
    
    print("\n--- Testing Custom Input typing 28px ---")
    input_el = page.locator(".custom-radius-input")
    input_el.fill("28")
    page.wait_for_timeout(300)
    val_badge = page.evaluate("() => { const b = document.querySelector('.custom-radius-val-badge'); return b ? b.textContent : 'none'; }")
    phone_link_rad = page.evaluate("() => { const l = document.querySelector('.phone__link'); return l ? window.getComputedStyle(l).borderRadius : 'none'; }")
    print(f"Typed 28 -> Badge: {val_badge} | Phone link radius: {phone_link_rad}")

    # 4. Test clicking Save
    print("\n--- Testing Save ---")
    page.click(".customize-topbar__save-btn")
    page.wait_for_timeout(600)
    save_modal = page.evaluate("() => !!document.querySelector('.save-modal-overlay')")
    print(f"Save modal shown: {save_modal}")
    if save_modal:
        page.click(".save-modal-btn--save")
        page.wait_for_timeout(1000)

    # 5. Check persistence after reload
    print("\n--- Testing Persistence After Page Reload ---")
    page.reload(wait_until='domcontentloaded')
    page.wait_for_timeout(1000)
    reloaded_link_rad = page.evaluate("() => { const l = document.querySelector('.phone__link'); return l ? window.getComputedStyle(l).borderRadius : 'none'; }")
    reloaded_store = page.evaluate("() => ({ btnShape: window.Store.state.profile.btnShape, btnRadius: window.Store.state.profile.btnRadius, customRadius: window.Store.state.profile.customRadius, styleCustom: window.Store.style().customRadius })")
    print(f"Reloaded phone link radius: {reloaded_link_rad} | Store: {reloaded_store}")

    # 6. Check Public Bio page
    print("\n--- Testing Public Bio Page ---")
    user_handle = page.evaluate("() => (window.Store && window.Store.state.user && window.Store.state.user.handle) || 'nightwolf'")
    page.goto(f"http://127.0.0.1:5200/#/u/{user_handle}", wait_until='domcontentloaded')
    page.wait_for_timeout(1000)
    bio_link_rad = page.evaluate("() => { const l = document.querySelector('.bio-link'); return l ? window.getComputedStyle(l).borderRadius : 'none'; }")
    print(f"Public Bio page link radius: {bio_link_rad}")

    browser.close()
