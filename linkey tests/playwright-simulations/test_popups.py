import os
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

    page.goto("http://127.0.0.1:5200/#/links")
    page.wait_for_timeout(1000)

    # Click on sidebar profile
    acct = page.locator('.sidebar__account').first
    acct.click()
    page.wait_for_timeout(500)

    page.screenshot(path=os.path.join(artifact_dir, "test_profile_popup.png"))
    print("Saved test_profile_popup.png")

    # Also test clicking notification button
    bell = page.locator('.sidebar__bell').first
    bell.click()
    page.wait_for_timeout(500)
    page.screenshot(path=os.path.join(artifact_dir, "test_notification_popup.png"))
    print("Saved test_notification_popup.png")

    browser.close()
