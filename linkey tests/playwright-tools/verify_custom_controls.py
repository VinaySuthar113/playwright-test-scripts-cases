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
        page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/custom_layout_controls_verified.png", full_page=False)
        print("Captured custom_layout_controls_verified.png successfully with Edge!")
        browser.close()

if __name__ == "__main__":
    main()
