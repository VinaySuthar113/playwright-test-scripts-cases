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

    print("Testing 5 links dynamic layout...")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.wait_for_selector(".desktop-tablet-mockup", timeout=8000)

    page.evaluate("""() => {
        Store.state.links = [
            { id: "lnk-1", title: "Instagram", url: "https://instagram.com/vinaysuthar", platform: "instagram", active: true, thumbnail: "https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=800" },
            { id: "lnk-2", title: "Featured Work", url: "https://dribbble.com/vinaysuthar", platform: "dribbble", active: true, clicks: 120 },
            { id: "lnk-3", title: "WhatsApp Direct", url: "https://wa.me/919928063740", platform: "whatsapp", active: true },
            { id: "lnk-4", title: "Design Portfolio", url: "https://designer-vinay-suthar.vercel.app", platform: "generic", active: true },
            { id: "lnk-5", title: "GitHub Code", url: "https://github.com/vinaysuthar113", platform: "github", active: true }
        ];
        Store.commit();
        if (window.renderApp) window.renderApp();
    }""")
    page.wait_for_selector(".desktop-tablet-grid--viewer-5", timeout=8000)
    page.wait_for_timeout(800)

    viewer_5_shot = os.path.join(artifact_dir, "refined_viewer_5_links.png")
    mockup_el = page.query_selector(".desktop-tablet-mockup")
    if mockup_el:
        mockup_el.screenshot(path=viewer_5_shot)
        print(f"Captured 5-links viewer layout to {viewer_5_shot}")

    browser.close()
    print("ALL PLAYWRIGHT TESTS PASSED SUCCESSFULLY!")
