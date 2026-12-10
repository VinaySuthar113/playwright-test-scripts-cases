import os
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})

        print("1. Loading Customize -> Text tab...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(600)

        page.click('button[data-tab="text"]')
        page.wait_for_timeout(400)

        select_loc = page.locator('select[data-action="set-page-font-select"]')
        assert select_loc.count() == 1, "Font select must exist!"

        # Check dropdown UI computed styles
        styles = page.evaluate("""() => {
            const el = document.querySelector('select[data-action="set-page-font-select"]');
            const comp = window.getComputedStyle(el);
            return {
                appearance: comp.appearance,
                borderRadius: comp.borderRadius,
                height: comp.height,
                paddingLeft: comp.paddingLeft,
                paddingRight: comp.paddingRight,
                bgPosition: comp.backgroundPosition,
                bgImage: comp.backgroundImage,
                fontFamily: comp.fontFamily
            };
        }""")
        print("Dropdown Computed Styles:", styles, flush=True)
        assert styles["appearance"] == "none", "Appearance must be none for custom dropdown styling!"
        assert styles["paddingRight"] == "48px", f"Expected padding-right 48px, got {styles['paddingRight']}"
        assert "right 18px" in styles["bgPosition"] or "18px" in styles["bgPosition"], f"Drop icon position must be padded from right (got {styles['bgPosition']})"
        assert "data:image/svg+xml" in styles["bgImage"], "Must use custom design system SVG chevron!"

        # 2. Test selecting 'playfair' (Playfair Display)
        print("2. Selecting 'playfair'...", flush=True)
        select_loc.select_option("playfair")
        page.wait_for_timeout(400)

        playfair_info = page.evaluate("""() => {
            const select = document.querySelector('select[data-action="set-page-font-select"]');
            const phone = document.querySelector('.phone');
            const linkText = document.querySelector('.phone__link-text');
            const name = document.querySelector('.phone__name');
            return {
                selectFont: select.style.fontFamily || window.getComputedStyle(select).fontFamily,
                previewFontVar: window.getComputedStyle(phone).getPropertyValue('--p-font'),
                linkFont: window.getComputedStyle(linkText).fontFamily,
                nameFont: window.getComputedStyle(name).fontFamily
            };
        }""")
        print("Playfair Info:", playfair_info, flush=True)
        assert "Playfair" in playfair_info["selectFont"], "Select element must display in Playfair font!"
        assert "Playfair" in playfair_info["linkFont"], "Preview link must display in Playfair font!"

        # Screenshot Playfair Display
        screen_playfair = os.path.join(ARTIFACT_DIR, "verify_dropdown_playfair_applied.png")
        page.screenshot(path=screen_playfair, clip={"x": 260, "y": 60, "width": 1150, "height": 600})
        print(f"Captured {screen_playfair}", flush=True)

        # 3. Test selecting 'audiowide' (Audiowide)
        print("3. Selecting 'audiowide'...", flush=True)
        select_loc.select_option("audiowide")
        page.wait_for_timeout(400)

        audiowide_info = page.evaluate("""() => {
            const select = document.querySelector('select[data-action="set-page-font-select"]');
            const phone = document.querySelector('.phone');
            const linkText = document.querySelector('.phone__link-text');
            return {
                selectFont: select.style.fontFamily || window.getComputedStyle(select).fontFamily,
                linkFont: window.getComputedStyle(linkText).fontFamily
            };
        }""")
        print("Audiowide Info:", audiowide_info, flush=True)
        assert "Audiowide" in audiowide_info["selectFont"], "Select element must display in Audiowide font!"
        assert "Audiowide" in audiowide_info["linkFont"], "Preview link must display in Audiowide font!"

        # Screenshot Audiowide
        screen_audiowide = os.path.join(ARTIFACT_DIR, "verify_dropdown_audiowide_applied.png")
        page.screenshot(path=screen_audiowide, clip={"x": 260, "y": 60, "width": 1150, "height": 600})
        print(f"Captured {screen_audiowide}", flush=True)

        # 4. Test selecting 'poppins' (Poppins)
        print("4. Selecting 'poppins'...", flush=True)
        select_loc.select_option("poppins")
        page.wait_for_timeout(400)

        # Screenshot Poppins
        screen_poppins = os.path.join(ARTIFACT_DIR, "verify_dropdown_poppins_applied.png")
        page.screenshot(path=screen_poppins, clip={"x": 260, "y": 60, "width": 1150, "height": 600})
        print(f"Captured {screen_poppins}", flush=True)

        # 5. Header tab Title Font dropdown
        print("5. Checking Header tab Title font dropdown...", flush=True)
        page.click('button[data-tab="header"]')
        page.wait_for_timeout(400)

        title_select = page.locator('select[data-action="set-title-font"]')
        title_styles = page.evaluate("""() => {
            const el = document.querySelector('select[data-action="set-title-font"]');
            const comp = window.getComputedStyle(el);
            return {
                appearance: comp.appearance,
                paddingRight: comp.paddingRight,
                bgPosition: comp.backgroundPosition
            };
        }""")
        print("Title Dropdown Computed Styles:", title_styles, flush=True)
        assert title_styles["appearance"] == "none", "Title dropdown must have appearance none!"
        assert title_styles["paddingRight"] == "48px", "Title dropdown must have 48px padding right!"

        title_select.select_option("playfair")
        page.wait_for_timeout(400)
        screen_header = os.path.join(ARTIFACT_DIR, "verify_header_title_font_dropdown.png")
        page.screenshot(path=screen_header, clip={"x": 260, "y": 60, "width": 1150, "height": 600})
        print(f"Captured {screen_header}", flush=True)

        print("ALL VERIFICATIONS PASSED 100%!", flush=True)
        browser.close()

if __name__ == "__main__":
    verify()
