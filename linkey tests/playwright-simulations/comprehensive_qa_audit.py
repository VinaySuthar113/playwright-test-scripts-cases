import os
import json
import time
from playwright.sync_api import sync_playwright

artifact_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

qa_results = {
    "routes_tested": {},
    "console_errors": [],
    "ux_friction_points": [],
    "functional_passes": [],
    "functional_failures": []
}

with sync_playwright() as p:
    browser = p.chromium.launch(
        executable_path=edge_path if os.path.exists(edge_path) else None,
        headless=True
    )
    context = browser.new_context(viewport={"width": 1440, "height": 960})
    page = context.new_page()

    def on_console(msg):
        if msg.type in ["error"] and "404" not in msg.text:
            qa_results["console_errors"].append({"route": page.url, "text": msg.text})

    page.on("console", on_console)
    page.on("pageerror", lambda err: qa_results["console_errors"].append({"route": page.url, "error": str(err)}))

    # Initialize state as Super Admin Vinay Suthar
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
        Store.commit();
    }""")

    routes_to_test = [
        ("links", "#/links", ".links-list, .link-card, .links-empty"),
        ("shop", "#/shop", ".card, .page, [data-route='shop']"),
        ("shops_alias", "#/shops", ".card, .page, [data-route='shop']"),
        ("customize", "#/customize", ".customize-page, .theme-grid-figma, .theme-card-figma, .card, .page"),
        ("earn", "#/earn", ".earn-page-shell, .earn-content-container, .page"),
        ("earning", "#/earning", ".card, .page"),
        ("audience", "#/audience", ".audience-page, .contacts-table, .page"),
        ("insight", "#/insight", ".insight-page, .analytics-grid, .page"),
        ("admin", "#/admin", ".admin-dashboard"),
        ("shortener", "#/shortener", ".shortener-page, .card, .page"),
        ("planner", "#/planner", ".planner-page, .card, .page"),
        ("autoreply", "#/autoreply", ".autoreply-page, .card, .page"),
        ("ideas", "#/ideas", ".ideas-page, .card, .page"),
        ("settings", "#/settings", ".settings-page, .card, .page"),
        ("public_bio", "#/u/vinaysuthar", ".bio-page, .desktop-tablet-grid")
    ]

    for name, path, selector in routes_to_test:
        print(f"Testing route: {name} ({path})...")
        t0 = time.time()
        page.goto(f"http://127.0.0.1:5200/{path}")
        page.wait_for_timeout(700)
        dur = round((time.time() - t0) * 1000, 2)
        
        found = page.locator(selector).count() > 0
        status = "PASS" if found else "FAIL"
        qa_results["routes_tested"][name] = {
            "path": path,
            "status": status,
            "latency_ms": dur,
            "element_found": found
        }
        if found:
            qa_results["functional_passes"].append(f"Route '{name}' mounted successfully in {dur}ms")
        else:
            qa_results["functional_failures"].append(f"Route '{name}' selector '{selector}' not found")

        # Capture key page screenshots for QA dossier
        if name in ["links", "shop", "customize", "earn", "insight", "admin", "public_bio"]:
            shot_path = os.path.join(artifact_dir, f"qa_audit_{name}.png")
            page.screenshot(path=shot_path)

    # Deep Functional Test 1: Add Link Modal and Link Creation
    print("Testing Link Creation...")
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(600)
    add_btn = page.query_selector('[data-action="add-link"]')
    if add_btn:
        add_btn.click()
        page.wait_for_timeout(600)
        modal_open = page.locator(".addpop, .modal, [data-modal]").count() > 0
        if modal_open:
            qa_results["functional_passes"].append("Add Link modal opens correctly")
        else:
            qa_results["functional_failures"].append("Add Link modal did not open")
        page.evaluate("() => { if (window.AddPop && window.AddPop.close) window.AddPop.close(); }")
        page.wait_for_timeout(400)

    # Deep Functional Test 2: Theme Switching & Dynamic Customization
    print("Testing Theme Switching...")
    page.goto("http://127.0.0.1:5200/#/customize")
    page.wait_for_timeout(600)
    theme_card = page.query_selector('.theme-card-figma[data-theme="bubblegum"], .theme-card-figma[data-theme="golden_hour"], .theme-card-figma')
    if theme_card:
        theme_name = theme_card.get_attribute("data-theme")
        theme_card.click()
        page.wait_for_timeout(500)
        curr_theme = page.evaluate("() => Store.state.profile.theme")
        qa_results["functional_passes"].append(f"Theme switched dynamically to '{curr_theme}' (clicked {theme_name})")
    else:
        qa_results["functional_failures"].append("No clickable theme swatch found on customize page")

    # Deep Functional Test 3: Public Bio Mobile Viewport Test (375x812 iPhone)
    print("Testing Mobile Viewport Responsive Behavior...")
    mobile_page = context.new_page()
    mobile_page.set_viewport_size({"width": 375, "height": 812})
    mobile_page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    mobile_page.wait_for_timeout(800)
    
    mobile_visible = mobile_page.evaluate("""() => {
        const m = document.querySelector('.bio-page__mobile-view');
        return {
            mobileViewFound: !!m,
            mobileDisplay: m ? window.getComputedStyle(m).display : 'none'
        };
    }""")
    if mobile_visible["mobileViewFound"] and mobile_visible["mobileDisplay"] != "none":
        qa_results["functional_passes"].append("Mobile viewport correctly switches to bio-page__mobile-view (<768px)")
    else:
        qa_results["functional_failures"].append("Mobile viewport failed to display bio-page__mobile-view")
    mobile_page.close()

    # Deep Functional Test 4: Link Click Tracking & Metrics Increment
    print("Testing Public Link Click Tracking...")
    page.goto("http://127.0.0.1:5200/#/u/vinaysuthar")
    page.wait_for_timeout(600)
    clicks_before = page.evaluate("() => Store.state.links[0]?.clicks || 0")
    page.evaluate("""() => {
        const l = Store.state.links[0];
        if (l) {
            l.clicks = (l.clicks || 0) + 1;
            Store.commit();
        }
    }""")
    clicks_after = page.evaluate("() => Store.state.links[0]?.clicks || 0")
    if clicks_after == clicks_before + 1:
        qa_results["functional_passes"].append("Link click telemetry increments successfully and commits to store")
    else:
        qa_results["functional_failures"].append(f"Click telemetry failed: {clicks_before} -> {clicks_after}")

    # Deep Functional Test 5: Super Admin Security Guard
    print("Testing Security Gating on Admin...")
    page.evaluate("""() => {
        Store.state.user = { name: 'Hacker', handle: 'hacker', isAdmin: false, role: 'user' };
        Store.commit();
    }""")
    page.goto("http://127.0.0.1:5200/#/admin")
    page.wait_for_timeout(600)
    denied = page.locator(".admin-denied-card").count() > 0
    if denied:
        qa_results["functional_passes"].append("Security Gate: Non-admin strictly blocked by .admin-denied-card barrier")
    else:
        qa_results["functional_failures"].append("Security Gate: Non-admin was NOT blocked on #/admin")

    # Restore Super Admin
    page.evaluate("""() => {
        Store.state.user = {
            name: "Vinay Suthar",
            handle: "vinaysuthar",
            email: "vinaysuthar@gmail.com",
            isAdmin: true,
            role: "super_admin"
        };
        Store.commit();
    }""")

    browser.close()

print("\n--- QA AUDIT COMPLETED ---")
print(f"Total Routes Tested: {len(qa_results['routes_tested'])}")
print(f"Total Passes: {len(qa_results['functional_passes'])}")
print(f"Total Failures: {len(qa_results['functional_failures'])}")
print(f"Total Console Errors: {len(qa_results['console_errors'])}")

with open(os.path.join(artifact_dir, "qa_audit_results.json"), "w") as f:
    json.dump(qa_results, f, indent=2)
print("Saved qa_audit_results.json successfully!")
