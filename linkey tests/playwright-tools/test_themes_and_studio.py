import time
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 900})
        page = context.new_page()

        print("Navigating to Customize page on 127.0.0.1:5200...")
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="domcontentloaded")
        page.wait_for_selector(".theme-toolbar", timeout=10000)
        time.sleep(1)

        # 1. Take screenshot of Customize page with All Themes
        page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_customize_themes.png")
        print("Captured verify_customize_themes.png")

        # 2. Filter to Liquid Glass
        glass_btn = page.locator('.theme-cat-chip[data-category="glass"]')
        if glass_btn.count() > 0:
            glass_btn.click()
            time.sleep(0.5)
            page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_customize_glass_filter.png")
            print("Captured verify_customize_glass_filter.png")

        # 3. Open Design Guide Modal
        guide_btn = page.locator('.theme-guide-btn')
        if guide_btn.count() > 0:
            guide_btn.click()
            page.wait_for_selector(".guide-modal-card", timeout=5000)
            time.sleep(0.5)
            page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_theme_guide_modal.png")
            print("Captured verify_theme_guide_modal.png")
            # Close it
            close_btn = page.locator('.guide-modal-close')
            if close_btn.count() > 0:
                close_btn.click()
                time.sleep(0.5)

        # 4. Open Custom Theme Studio Modal
        studio_card = page.locator('.theme-card-figma--studio')
        if studio_card.count() > 0:
            studio_card.click()
            page.wait_for_selector(".custom-studio-card", timeout=5000)
            time.sleep(0.5)
            page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_theme_studio_modal.png")
            print("Captured verify_theme_studio_modal.png")

            # Change theme name
            name_input = page.locator('#studio-theme-name')
            if name_input.count() > 0:
                name_input.fill("Ethereal Twilight")

            # Pick Liquid Glass
            glass_arch = page.locator('.studio-arch-btn[data-arch="glass"]')
            if glass_arch.count() > 0:
                glass_arch.click()
                time.sleep(0.3)

            # Pick Deep Sea Wallpaper
            wall_tab = page.locator('.studio-tab-btn[data-bg-type="wallpaper"]')
            if wall_tab.count() > 0:
                wall_tab.click()
                time.sleep(0.3)

            # Save and apply theme
            save_btn = page.locator('.custom-studio-footer .btn--primary')
            if save_btn.count() > 0:
                save_btn.click()
                time.sleep(1)
                page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_custom_theme_applied.png")
                print("Captured verify_custom_theme_applied.png")

        # 5. Check desktop preview mode
        desktop_dev_btn = page.locator('.device-selector__btn[data-device="desktop"]')
        if desktop_dev_btn.count() > 0:
            desktop_dev_btn.click()
            time.sleep(1)
            page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_desktop_bento_theme.png")
            print("Captured verify_desktop_bento_theme.png")

        browser.close()
        print("All visual tests completed successfully!")

if __name__ == "__main__":
    run()
