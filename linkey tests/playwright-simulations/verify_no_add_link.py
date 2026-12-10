import os
from playwright.sync_api import sync_playwright

artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=edge_path if os.path.exists(edge_path) else None,
        headless=True
    )
    
    context = browser.new_context(viewport={"width": 1440, "height": 960})
    page = context.new_page()

    # Setup exactly the 3 links from the user's screenshot
    print("Setting up user with 3 links (Instagram, WhatsApp, Portfolio)...")
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(1000)

    page.evaluate("""() => {
        Store.state.user = {
            name: "Vinay Suthar",
            handle: "vinaysuthar",
            email: "vinaysuthar@gmail.com",
            isAdmin: true,
            role: "super_admin"
        };
        Store.state.profile = Store.state.profile || {};
        Store.state.profile.title = "Vinay Suthar";
        Store.state.profile.bio = "Hello everyone, I am a newbie.";
        Store.state.profile.desktopLayout = "bento";
        Store.state.ui = Store.state.ui || {};
        Store.state.ui.previewDevice = "desktop";
        Store.state.links = [
            { id: "lnk_ig", title: "Instagram", url: "https://instagram.com/vinaysuthar", thumbnail: "https://images.unsplash.com/photo-1518709268805-4e9042af9f23", active: true },
            { id: "lnk_wa", title: "WhatsApp", url: "https://wa.me/919928063740", active: true },
            { id: "lnk_port", title: "Portfolio", url: "https://designer-vinay-suthar.vercel.app", active: true }
        ];
        Store.commit();
        if (window.Router) window.Router.refresh();
    }""")
    page.wait_for_timeout(1000)

    # 1. Test Editor Desktop Preview (#/links)
    print("Verifying Editor Desktop Preview (#/links)...")
    empty_in_editor = page.locator(".desktop-bento-tile--empty").count()
    print(f"Empty tiles in editor preview: {empty_in_editor}")
    assert empty_in_editor == 0, f"Expected 0 empty tiles in editor preview, got {empty_in_editor}"
    
    # Check for any '+ Add' text in preview
    preview_el = page.query_selector(".preview-desktop-wrap") or page.query_selector(".links-desktop-mockup-wrap")
    if preview_el:
        p_text = preview_el.inner_text()
        assert "+ Add Link" not in p_text, "Found '+ Add Link' in preview!"
        assert "+ Add Showcase" not in p_text, "Found '+ Add Showcase' in preview!"
        assert "+ Add Banner" not in p_text, "Found '+ Add Banner' in preview!"
        assert "+ Add Tile" not in p_text, "Found '+ Add Tile' in preview!"
        shot1 = os.path.join(artifact_dir, "preview_links_desktop_no_add.png")
        preview_el.screenshot(path=shot1)
        print(f"Captured clean editor preview to {shot1}")

    # 2. Test Customize Page (#/customize)
    print("Verifying Customize Page Preview (#/customize)...")
    page.goto("http://127.0.0.1:5200/#/customize")
    page.wait_for_timeout(1000)
    empty_in_cust = page.locator(".desktop-bento-tile--empty").count()
    print(f"Empty tiles in customize preview: {empty_in_cust}")
    assert empty_in_cust == 0, f"Expected 0 empty tiles in customize preview, got {empty_in_cust}"
    
    cust_banner = page.query_selector(".customize-pc-preview-banner")
    if cust_banner:
        shot2 = os.path.join(artifact_dir, "preview_customize_desktop_no_add.png")
        cust_banner.screenshot(path=shot2)
        print(f"Captured clean customize preview to {shot2}")

    # 3. Test Public Link View (#/u/vinaysuthar)
    print("Verifying Public Link View (#/u/vinaysuthar)...")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.wait_for_timeout(1000)
    empty_in_public = page.locator(".desktop-bento-tile--empty").count()
    print(f"Empty tiles in public link view: {empty_in_public}")
    assert empty_in_public == 0, f"Expected 0 empty tiles in public view, got {empty_in_public}"
    
    grid_el = page.query_selector(".desktop-tablet-grid")
    if grid_el:
        grid_class = grid_el.get_attribute("class")
        print(f"Grid class on public view: '{grid_class}'")
        assert "viewer-2x2" in grid_class, f"Expected viewer-2x2, got {grid_class}"
        g_text = grid_el.inner_text()
        assert "+ Add Link" not in g_text
        assert "+ Add Showcase" not in g_text
        assert "+ Add Banner" not in g_text
        assert "+ Add Tile" not in g_text

    shot3 = os.path.join(artifact_dir, "public_link_view_no_add.png")
    page.screenshot(path=shot3)
    print(f"Captured clean public view screenshot to {shot3}")

    browser.close()
    print("ALL TESTS PASSED: ZERO '+ Add' OPTIONS IN PREVIEW OR PUBLIC VIEW!")
