import time
from playwright.sync_api import sync_playwright

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=True,
            executable_path="C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe"
        )
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        url = "file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/links"
        page.goto(url)
        time.sleep(1.5)

        # Switch to desktop preview mode if toggle exists
        try:
            desktop_btn = page.query_selector('[data-action="set-preview-device"][data-device="desktop"]')
            if desktop_btn:
                desktop_btn.click()
                time.sleep(0.5)
        except Exception as e:
            print("device toggle:", e)

        page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/desktop_bento_polished.png", full_page=False)
        print("Captured desktop_bento_polished.png successfully!")

        # Also test profile dropdown
        try:
            account_btn = page.query_selector('[data-action="toggle-profile-menu"]')
            if account_btn:
                account_btn.click()
                time.sleep(0.5)
                page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/profile_dropdown_positioned.png", full_page=False)
                print("Captured profile_dropdown_positioned.png successfully!")
        except Exception as e:
            print("profile menu:", e)

        browser.close()

if __name__ == "__main__":
    main()
