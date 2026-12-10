import os
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def verify():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(600)

        # 1. Exact match crop corresponding to user's uploaded screenshot
        crop_path = os.path.join(ARTIFACT_DIR, "verify_customization_and_filters_breathing_space.png")
        page.screenshot(path=crop_path, clip={"x": 260, "y": 60, "width": 800, "height": 220})
        print(f"Captured {crop_path}")

        # 2. Desktop full view
        desktop_path = os.path.join(ARTIFACT_DIR, "verify_customize_desktop_breathing_space.png")
        page.screenshot(path=desktop_path, full_page=False)
        print(f"Captured {desktop_path}")

        # 3. Mobile view
        page.set_viewport_size({"width": 420, "height": 850})
        page.wait_for_timeout(300)
        mobile_path = os.path.join(ARTIFACT_DIR, "verify_customize_mobile_breathing_space.png")
        page.screenshot(path=mobile_path, full_page=False)
        print(f"Captured {mobile_path}")

        browser.close()

if __name__ == "__main__":
    verify()
