import os
import time
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def test_font_selection():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})

        print("1. Navigating to Customize -> Text tab...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(600)

        # Switch to Text tab
        page.click('button[data-tab="text"]')
        page.wait_for_timeout(400)

        # Verify font select element exists
        font_select = page.locator('select[data-action="set-page-font-select"]')
        assert font_select.count() == 1, "Font select must exist!"

        initial_val = font_select.input_value()
        print(f"Initial font value: {initial_val}", flush=True)

        # 2. Simulate user click on font select - MUST NOT CLOSE or trigger refresh
        print("2. Clicking font select...", flush=True)
        font_select.click()
        page.wait_for_timeout(200)

        # Ensure the select is still present in DOM and active
        assert font_select.is_visible(), "Font select must remain visible after click!"

        # 3. Choose 'playfair' (Playfair Display)
        print("3. Selecting 'playfair' from dropdown...", flush=True)
        font_select.select_option("playfair")
        page.wait_for_timeout(400)

        new_val = font_select.input_value()
        print(f"New font value: {new_val}", flush=True)
        assert new_val == "playfair", f"Expected 'playfair', got {new_val}"

        # Check preview font style applied
        preview_font = page.evaluate("""() => {
            const phone = document.querySelector('.phone');
            return phone ? window.getComputedStyle(phone).getPropertyValue('--p-font') : '';
        }""")
        print(f"Preview computed --p-font: {preview_font}", flush=True)
        assert "Playfair" in preview_font, "Preview --p-font must contain Playfair!"

        # Screenshot Playfair Display active
        screen_playfair = os.path.join(ARTIFACT_DIR, "verify_font_select_playfair.png")
        page.screenshot(path=screen_playfair, clip={"x": 240, "y": 60, "width": 1200, "height": 600})
        print(f"Captured {screen_playfair}", flush=True)

        # 4. Choose 'poppins'
        print("4. Selecting 'poppins' from dropdown...", flush=True)
        font_select.select_option("poppins")
        page.wait_for_timeout(400)
        assert font_select.input_value() == "poppins", "Font value should be poppins!"

        # Screenshot Poppins active
        screen_poppins = os.path.join(ARTIFACT_DIR, "verify_font_select_poppins.png")
        page.screenshot(path=screen_poppins, clip={"x": 240, "y": 60, "width": 1200, "height": 600})
        print(f"Captured {screen_poppins}", flush=True)

        # 5. Test Header tab title font select
        print("5. Testing Header tab Title font dropdown...", flush=True)
        page.click('button[data-tab="header"]')
        page.wait_for_timeout(400)

        title_select = page.locator('select[data-action="set-title-font"]')
        assert title_select.count() == 1, "Title font select must exist!"
        title_select.click()
        page.wait_for_timeout(200)
        assert title_select.is_visible(), "Title select must remain visible after click!"

        title_select.select_option("Poppins")
        page.wait_for_timeout(400)
        assert title_select.input_value() == "Poppins", "Title font should be Poppins!"

        screen_header = os.path.join(ARTIFACT_DIR, "verify_font_select_header_title.png")
        page.screenshot(path=screen_header, clip={"x": 240, "y": 60, "width": 1200, "height": 600})
        print(f"Captured {screen_header}", flush=True)

        print("ALL FONT SELECT TESTS PASSED 100%!", flush=True)
        browser.close()

if __name__ == "__main__":
    test_font_selection()
