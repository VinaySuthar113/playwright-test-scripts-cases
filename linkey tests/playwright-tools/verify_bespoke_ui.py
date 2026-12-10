import os
import time
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1400, "height": 900})
        page = context.new_page()

        print("1. Navigating to Customize page...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(800)

        screen1 = os.path.join(ARTIFACT_DIR, "verify_bespoke_toolbar.png")
        page.screenshot(path=screen1, full_page=False)
        print("Captured verify_bespoke_toolbar.png", flush=True)

        # 2. Click "✨ Ask Custom Theme" button
        print("2. Opening Ask Custom Theme modal...", flush=True)
        ask_btn = page.locator('.theme-ask-btn')
        ask_btn.click()
        page.wait_for_timeout(600)

        screen2 = os.path.join(ARTIFACT_DIR, "verify_ask_custom_modal.png")
        page.screenshot(path=screen2, full_page=False)
        print("Captured verify_ask_custom_modal.png", flush=True)

        # 3. Fill out the request form
        print("3. Submitting theme request...", flush=True)
        page.fill("#req-theme-concept", "Nordic Obsidian Atelier")
        page.click('.request-chip[data-palette="Obsidian Black, Electric Cyan, Neon Magenta"]')
        page.select_option("#req-theme-archetype", "Retro Cyber")
        page.fill("#req-theme-notes", "Looking for crisp glowing cyan edges with high-contrast obsidian cards.")
        page.wait_for_timeout(300)

        page.click('button[data-action="submit-theme-request"]')
        page.wait_for_timeout(800)

        # 4. Navigate to Admin page
        print("4. Navigating to Admin console...", flush=True)
        page.goto("http://127.0.0.1:5200/#/admin", wait_until="networkidle")
        page.wait_for_timeout(800)

        screen3 = os.path.join(ARTIFACT_DIR, "verify_admin_requests_inbox.png")
        page.screenshot(path=screen3, full_page=False)
        print("Captured verify_admin_requests_inbox.png", flush=True)

        # 5. Click "🎨 Craft Theme in Studio"
        print("5. Crafting bespoke theme in studio...", flush=True)
        craft_btn = page.query_selector('button[data-action="admin-craft-bespoke-theme"]')
        if craft_btn:
            craft_btn.click()
            page.wait_for_timeout(800)

            screen4 = os.path.join(ARTIFACT_DIR, "verify_bespoke_studio_modal.png")
            page.screenshot(path=screen4, full_page=False)
            print("Captured verify_bespoke_studio_modal.png", flush=True)

            # Click Save & Deliver
            page.click('button[data-action="save-custom-theme-studio"]')
            page.wait_for_timeout(800)

        # 6. Go back to Customize to inspect and apply bespoke theme
        print("6. Navigating back to Customize...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(800)

        bespoke_chip = page.locator('.theme-cat-chip[data-category="bespoke"]')
        if bespoke_chip.count():
            bespoke_chip.click()
            page.wait_for_timeout(600)

        # Click the bespoke theme card to apply it
        bespoke_card = page.locator('.theme-card-figma--bespoke').first
        if bespoke_card.count():
            print("Applying bespoke theme...", flush=True)
            bespoke_card.click()
            page.wait_for_timeout(800)

        screen5 = os.path.join(ARTIFACT_DIR, "verify_bespoke_theme_active.png")
        page.screenshot(path=screen5, full_page=False)
        print("Captured verify_bespoke_theme_active.png", flush=True)

        # 7. Capture live preview
        print("7. Navigating to live preview...", flush=True)
        page.goto("http://127.0.0.1:5200/#/preview", wait_until="networkidle")
        page.wait_for_timeout(800)

        screen6 = os.path.join(ARTIFACT_DIR, "verify_bespoke_live_preview.png")
        page.screenshot(path=screen6, full_page=False)
        print("Captured verify_bespoke_live_preview.png", flush=True)

        browser.close()
        print("Playwright bespoke verification completed successfully!", flush=True)

if __name__ == "__main__":
    run()
