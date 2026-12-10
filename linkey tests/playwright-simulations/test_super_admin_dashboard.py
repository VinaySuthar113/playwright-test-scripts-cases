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
    
    context = browser.new_context(viewport={"width": 1440, "height": 960})
    page = context.new_page()

    # 1. Setup user as Vinay Suthar (Super Admin)
    print("Setting up Super Admin session for Vinay Suthar...")
    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(1000)

    page.evaluate("""() => {
        Store.updateUser({
            name: "Vinay Suthar",
            handle: "vinaysuthar",
            email: "vinaysuthar@gmail.com",
            isAdmin: true,
            role: "super_admin"
        });
    }""")

    # 2. Navigate to Super Admin Dashboard
    print("Navigating to Super Admin Dashboard (#/admin)...")
    page.evaluate("""() => { window.location.hash = '#/admin'; }""")
    page.wait_for_selector(".admin-dashboard", timeout=8000)
    page.wait_for_timeout(1000)

    # Verify Title & Header
    title_text = page.inner_text(".admin-header__title")
    print(f"Admin Dashboard Title: '{title_text}'")
    assert "Super Admin Dashboard" in title_text

    # Capture Full Dashboard Screenshot
    full_shot = os.path.join(artifact_dir, "super_admin_dashboard_full.png")
    page.screenshot(path=full_shot)
    print(f"Captured full dashboard to {full_shot}")

    # Capture KPI Cards
    kpi_el = page.query_selector(".admin-kpi-grid")
    if kpi_el:
        kpi_shot = os.path.join(artifact_dir, "super_admin_kpi_cards.png")
        kpi_el.screenshot(path=kpi_shot)
        print(f"Captured KPI cards to {kpi_shot}")

    # Verify KPI counts
    kpi_texts = page.evaluate("""() => {
        const cards = Array.from(document.querySelectorAll('.admin-kpi-card'));
        return cards.map(c => ({
            label: c.querySelector('.admin-kpi-label')?.innerText.trim(),
            val: c.querySelector('.admin-kpi-value')?.innerText.trim()
        }));
    }""")
    print("KPIs:", kpi_texts)

    # 3. Test Creator Table & Actions
    table_el = page.query_selector(".admin-table-card")
    if table_el:
        table_shot = os.path.join(artifact_dir, "super_admin_creators_table.png")
        table_el.screenshot(path=table_shot)
        print(f"Captured creators table to {table_shot}")

    # Verify Status Toggle (Deactivate / Activate)
    print("Testing Creator Status Toggle...")
    deact_btn = page.query_selector('button[data-action="admin-toggle-user-status"][data-id="usr_maya"]')
    if deact_btn:
        btn_text = deact_btn.inner_text()
        print(f"Maya Kapoor button before click: '{btn_text}'")
        deact_btn.click()
        page.wait_for_timeout(600)
        
        # Check updated status
        new_btn = page.query_selector('button[data-action="admin-toggle-user-status"][data-id="usr_maya"]')
        new_text = new_btn.inner_text() if new_btn else ""
        print(f"Maya Kapoor button after click: '{new_text}'")
        assert "Activate" in new_text, f"Expected 'Activate', got '{new_text}'"

        # Toggle back to active
        new_btn.click()
        page.wait_for_timeout(600)
        reverted_btn = page.query_selector('button[data-action="admin-toggle-user-status"][data-id="usr_maya"]')
        print(f"Maya Kapoor status reverted: '{reverted_btn.inner_text()}'")
        assert "Deactivate" in reverted_btn.inner_text()

    # 4. Test Search
    print("Testing Real-Time Search...")
    search_input = page.query_selector("#admin-user-search")
    if search_input:
        search_input.fill("elena")
        page.wait_for_timeout(600)
        row_names = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('.admin-user-name')).map(el => el.innerText.trim());
        }""")
        print("Rows after searching 'elena':", row_names)
        assert len(row_names) == 1 and "Elena" in row_names[0]
        
        # Clear search
        search_input.fill("")
        page.wait_for_timeout(600)

    # 5. Test Filter Tabs
    print("Testing Filter Tabs...")
    active_tab = page.query_selector('button[data-action="admin-filter-status"][data-status="active"]')
    if active_tab:
        active_tab.click()
        page.wait_for_timeout(600)
        status_pills = page.evaluate("""() => {
            return Array.from(document.querySelectorAll('.admin-pill')).map(el => el.innerText.trim());
        }""")
        print("Status pills in Active tab:", status_pills)
        assert all("Active" in p for p in status_pills)

    # Reset to All tab
    all_tab = page.query_selector('button[data-action="admin-filter-status"][data-status="all"]')
    if all_tab:
        all_tab.click()
        page.wait_for_timeout(600)

    # Capture Revenue Breakdown & Insights
    insights_el = page.query_selector(".admin-grid-split")
    if insights_el:
        insights_shot = os.path.join(artifact_dir, "super_admin_revenue_breakdown.png")
        insights_el.screenshot(path=insights_shot)
        print(f"Captured revenue breakdown to {insights_shot}")

    # 6. Test Security / Access Denied for Unauthorized User
    print("Testing Security Barrier for Non-Admin User...")
    page.evaluate("""() => {
        Store.updateUser({
            name: "John Doe",
            handle: "johndoe",
            email: "john@random.com",
            isAdmin: false,
            role: "creator"
        });
        window.location.hash = '#/links';
    }""")
    page.wait_for_timeout(600)
    
    # Try visiting #/admin as non-admin
    page.evaluate("""() => {
        window.location.hash = '#/admin';
    }""")
    page.wait_for_timeout(1000)

    denied_card = page.query_selector(".admin-denied-card")
    print("Found denied_card:", bool(denied_card))
    assert denied_card is not None, "Expected .admin-denied-card to be rendered for non-admin user"
    denied_shot = os.path.join(artifact_dir, "super_admin_access_denied_security.png")
    denied_card.screenshot(path=denied_shot)
    print(f"Captured access denied shield to {denied_shot}")
    print("Security barrier verified: .admin-denied-card rendered for non-admin!")

    # Restore Super Admin session
    page.evaluate("""() => {
        Store.updateUser({
            name: "Vinay Suthar",
            handle: "vinaysuthar",
            email: "vinaysuthar@gmail.com",
            isAdmin: true,
            role: "super_admin"
        });
        window.location.hash = '#/admin';
    }""")
    page.wait_for_timeout(600)

    browser.close()
    print("ALL SUPER ADMIN TESTS PASSED PERFECTLY!")
