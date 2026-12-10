import os
import time
from playwright.sync_api import sync_playwright

artifacts_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=edge_path, headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()

        # 1. Test fresh load: Navbar closed by default
        page.goto("http://127.0.0.1:5200/#/links")
        page.wait_for_selector(".sidebar", timeout=6000)
        time.sleep(1)

        # Check if sub menus are hidden
        sub_my_links = page.query_selector('[data-sub="my-links"]')
        is_my_links_hidden = sub_my_links.get_attribute("hidden") is not None if sub_my_links else False
        sub_earn = page.query_selector('[data-sub="earn"]')
        is_earn_hidden = sub_earn.get_attribute("hidden") is not None if sub_earn else False
        print(f"1. Navbar sublinks hidden by default: my-links={is_my_links_hidden}, earn={is_earn_hidden}")
        page.screenshot(path=os.path.join(artifacts_dir, "verify_navbar_closed_default.png"))

        # 2. Click caret on My Links to open accordion
        caret = page.query_selector('[data-expand="my-links"] .nav__caret')
        if caret:
            caret.click()
            time.sleep(0.5)
            is_my_links_open_now = page.query_selector('[data-sub="my-links"]').get_attribute("hidden") is None
            print(f"2. My Links opened after clicking caret: {is_my_links_open_now}")
            page.screenshot(path=os.path.join(artifacts_dir, "verify_navbar_expanded_on_click.png"))

        # 3. Test Profile Popup (Unclipped)
        acc_btn = page.query_selector('.sidebar__account')
        if acc_btn:
            acc_btn.click()
            time.sleep(0.5)
            pop = page.query_selector('.profile-dropdown-card')
            print(f"3. Profile dropdown visible: {pop is not None}")
            page.screenshot(path=os.path.join(artifacts_dir, "verify_profile_popup_uncut.png"))
            # Close it by clicking outside
            page.mouse.click(600, 300)
            time.sleep(0.3)

        # 4. Test Notification Bell
        bell_btn = page.query_selector('.sidebar__bell')
        if bell_btn:
            bell_btn.click()
            time.sleep(0.8)
            current_hash = page.evaluate("() => window.location.hash")
            print(f"4. Bell button clicked, current URL hash: {current_hash}")
            page.screenshot(path=os.path.join(artifacts_dir, "verify_notifications_working.png"))

        # Go back to links
        page.goto("http://127.0.0.1:5200/#/links")
        time.sleep(0.8)

        # 5. Test PC to Phone / Phone to PC Toggle Button
        desktop_toggle_btn = page.query_selector('[data-action="set-preview-device"][data-device="desktop"]')
        if desktop_toggle_btn:
            desktop_toggle_btn.click()
            time.sleep(0.8)
            has_desktop_preview = page.query_selector('.preview-desktop-wrap') is not None
            print(f"5a. Switched to PC layout preview: {has_desktop_preview}")
            page.screenshot(path=os.path.join(artifacts_dir, "verify_pc_preview_toggle.png"))

            # Switch back to phone
            phone_toggle_btn = page.query_selector('[data-action="set-preview-device"][data-device="phone"]')
            if phone_toggle_btn:
                phone_toggle_btn.click()
                time.sleep(0.8)
                has_phone_preview = page.query_selector('.preview-phone-wrap') is not None
                print(f"5b. Switched back to Phone preview: {has_phone_preview}")
                page.screenshot(path=os.path.join(artifacts_dir, "verify_phone_preview_toggle.png"))

        # 6. Apply Bubblegum Theme and Verify Device Size & Exact Styling
        page.goto("http://127.0.0.1:5200/#/customize")
        time.sleep(1)
        # Select bubblegum theme via JS or button
        page.evaluate("() => { window.Store.setTheme('bubblegum'); window.refresh && window.refresh(); }")
        time.sleep(0.8)
        page.screenshot(path=os.path.join(artifacts_dir, "verify_bubblegum_exact.png"))
        print("6. Bubblegum theme applied and screenshotted")

        # 7. Check Insights tab inside Data drawer (on links page)
        page.goto("http://127.0.0.1:5200/#/links")
        time.sleep(0.8)
        # Open the first link's data drawer if exists
        data_btn = page.query_selector('[data-action="open-link-drawer"][data-drawer="data"]')
        if data_btn:
            data_btn.click()
            time.sleep(0.6)
            page.screenshot(path=os.path.join(artifacts_dir, "verify_insights_tab_fixed.png"))
            print("7. Data drawer with Insights tab captured")
        else:
            print("7. No link with data drawer found, checking drawer directly")

        browser.close()

if __name__ == "__main__":
    run()
