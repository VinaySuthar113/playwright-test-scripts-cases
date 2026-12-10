import os
import time
from playwright.sync_api import sync_playwright

artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=edge_path if os.path.exists(edge_path) else None,
        headless=True
    )
    
    # Desktop viewport for PC bento
    context = browser.new_context(viewport={"width": 1400, "height": 900})
    page = context.new_page()

    # 1. Test public page
    print("Navigating to public page...")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.wait_for_selector(".desktop-tablet-mockup", timeout=8000)
    page.wait_for_timeout(1000)

    # Capture public view screenshot
    pub_shot = os.path.join(artifact_dir, "refined_public_bento.png")
    page.screenshot(path=pub_shot)
    print(f"Captured public bento to {pub_shot}")

    # Capture tablet mockup close-up
    mockup_el = page.query_selector(".desktop-tablet-mockup")
    if mockup_el:
        mockup_shot = os.path.join(artifact_dir, "refined_public_tablet_closeup.png")
        mockup_el.screenshot(path=mockup_shot)
        print(f"Captured mockup close-up to {mockup_shot}")

    # Test click tracking logic on a bio link
    initial_clicks = page.evaluate("""() => {
        const raw = localStorage.getItem('linkey.state.v1');
        if (!raw) return 0;
        const state = JSON.parse(raw);
        const l0 = state.links && state.links[0];
        return l0 ? (Number(l0.clicks) || 0) : 0;
    }""")
    print(f"Initial clicks on link 0: {initial_clicks}")

    # Click on the first bio link
    page.evaluate("""() => {
        const el = document.querySelector('[data-bio-link]');
        if (el) el.click();
    }""")
    page.wait_for_timeout(500)

    new_clicks = page.evaluate("""() => {
        const raw = localStorage.getItem('linkey.state.v1');
        if (!raw) return 0;
        const state = JSON.parse(raw);
        const l0 = state.links && state.links[0];
        return l0 ? (Number(l0.clicks) || 0) : 0;
    }""")
    print(f"Clicks after clicking bio link: {new_clicks}")
    assert new_clicks == initial_clicks + 1, f"Expected {initial_clicks + 1}, got {new_clicks}"
    print("Click tracking verified: +1 recorded in Store state!")

    # 2. Test links editor view
    print("Navigating to links page...")
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_selector(".preview-rail__pill", timeout=8000)
    page.wait_for_timeout(1000)

    # Check header pill text
    pill_text = page.inner_text(".preview-rail__pill")
    print(f"Header pill text: '{pill_text.strip()}'")
    assert "linkey.app/" in pill_text, f"Expected 'linkey.app/' in pill text, got '{pill_text}'"
    print("Header pill verified: shows linkey.app/<handle> cleanly!")

    editor_phone_shot = os.path.join(artifact_dir, "refined_editor_links_phone.png")
    page.screenshot(path=editor_phone_shot)
    print(f"Captured links editor phone view to {editor_phone_shot}")

    # Toggle to PC Desktop mode
    pc_btn = page.query_selector('.preview-rail__toggle-btn[data-device="desktop"]')
    if pc_btn:
        pc_btn.click()
        page.wait_for_timeout(1000)

    editor_pc_shot = os.path.join(artifact_dir, "refined_editor_links_desktop.png")
    page.screenshot(path=editor_pc_shot)
    print(f"Captured links editor desktop view to {editor_pc_shot}")

    # 3. Test customize view
    print("Navigating to customize page...")
    page.goto("http://127.0.0.1:5200/#/customize")
    page.wait_for_timeout(1000)

    customize_shot = os.path.join(artifact_dir, "refined_customize_desktop.png")
    page.screenshot(path=customize_shot)
    print(f"Captured customize page to {customize_shot}")

    # 4. Test 4-link and 5-link viewer layout rendering
    print("Testing 4 links dynamic layout...")
    page.evaluate("""() => {
        Store.state.links = [
            { id: "lnk-1", title: "Instagram", url: "https://instagram.com/vinaysuthar", platform: "instagram", active: true, thumbnail: "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800" },
            { id: "lnk-2", title: "Featured Work", url: "https://dribbble.com/vinaysuthar", platform: "dribbble", active: true, clicks: 120 },
            { id: "lnk-3", title: "WhatsApp Direct", url: "https://wa.me/919928063740", platform: "whatsapp", active: true },
            { id: "lnk-4", title: "Design Portfolio", url: "https://designer-vinay-suthar.vercel.app", platform: "generic", active: true }
        ];
        Store.commit();
    }""")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.reload()
    page.wait_for_selector(".desktop-tablet-grid--viewer-4", timeout=8000)
    page.wait_for_timeout(800)

    viewer_4_shot = os.path.join(artifact_dir, "refined_viewer_4_links.png")
    mockup_el = page.query_selector(".desktop-tablet-mockup")
    if mockup_el:
        mockup_el.screenshot(path=viewer_4_shot)
        print(f"Captured 4-links viewer layout to {viewer_4_shot}")

    print("Testing 5 links dynamic layout...")
    page.evaluate("""() => {
        Store.state.links = [
            { id: "lnk-1", title: "Instagram", url: "https://instagram.com/vinaysuthar", platform: "instagram", active: true, thumbnail: "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800" },
            { id: "lnk-2", title: "Featured Work", url: "https://dribbble.com/vinaysuthar", platform: "dribbble", active: true, clicks: 120 },
            { id: "lnk-3", title: "WhatsApp Direct", url: "https://wa.me/919928063740", platform: "whatsapp", active: true },
            { id: "lnk-4", title: "Design Portfolio", url: "https://designer-vinay-suthar.vercel.app", platform: "generic", active: true },
            { id: "lnk-5", title: "GitHub Code", url: "https://github.com/vinaysuthar113", platform: "github", active: true }
        ];
        Store.commit();
    }""")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.reload()
    page.wait_for_selector(".desktop-tablet-grid--viewer-5", timeout=8000)
    page.wait_for_timeout(800)

    viewer_5_shot = os.path.join(artifact_dir, "refined_viewer_5_links.png")
    mockup_el = page.query_selector(".desktop-tablet-mockup")
    if mockup_el:
        mockup_el.screenshot(path=viewer_5_shot)
        print(f"Captured 5-links viewer layout to {viewer_5_shot}")

    browser.close()
    print("ALL PLAYWRIGHT TESTS PASSED SUCCESSFULLY!")
