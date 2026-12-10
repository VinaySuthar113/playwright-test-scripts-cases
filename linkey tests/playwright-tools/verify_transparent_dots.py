import os
import time
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def run():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 950})
        page = context.new_page()

        print("1. Opening Customize page...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(800)

        # 1. Check mobile 3-dot styles
        print("2. Checking mobile phone 3-dot button styles...", flush=True)
        mobile_style = page.evaluate("""() => {
            const dots = document.querySelector('.phone__link .preview-dots-btn');
            if (!dots) return null;
            const comp = window.getComputedStyle(dots);
            return {
                bgColor: comp.backgroundColor,
                bgImage: comp.backgroundImage,
                border: comp.border,
                boxShadow: comp.boxShadow,
                backdropFilter: comp.backdropFilter
            };
        }""")
        print("Mobile 3-dot computed styles:", mobile_style, flush=True)
        assert mobile_style["bgColor"] == "rgba(0, 0, 0, 0)", "Mobile 3-dot background must be transparent!"
        assert mobile_style["bgImage"] == "none", "Mobile 3-dot background-image must be none!"

        screen_mobile = os.path.join(ARTIFACT_DIR, "verify_transparent_dots_mobile.png")
        page.screenshot(path=screen_mobile, full_page=False)
        print("Captured verify_transparent_dots_mobile.png", flush=True)

        # 2. Check PC desktop bento 3-dot styles
        print("3. Navigating to Preview page for PC desktop mockup...", flush=True)
        page.goto("http://127.0.0.1:5200/#/preview", wait_until="networkidle")
        page.wait_for_timeout(800)

        pc_style = page.evaluate("""() => {
            const dots = document.querySelector('.desktop-bento__dots');
            if (!dots) return null;
            const comp = window.getComputedStyle(dots);
            return {
                bgColor: comp.backgroundColor,
                bgImage: comp.backgroundImage,
                border: comp.border,
                boxShadow: comp.boxShadow,
                backdropFilter: comp.backdropFilter
            };
        }""")
        print("PC 3-dot computed styles:", pc_style, flush=True)
        assert pc_style["bgColor"] == "rgba(0, 0, 0, 0)", "PC 3-dot background must be transparent!"
        assert pc_style["bgImage"] == "none", "PC 3-dot background-image must be none!"

        screen_pc = os.path.join(ARTIFACT_DIR, "verify_transparent_dots_pc.png")
        page.screenshot(path=screen_pc, full_page=False)
        print("Captured verify_transparent_dots_pc.png", flush=True)

        # Click the 3-dot button to verify menu popover still works
        pc_dot = page.locator('.desktop-bento__dots').first
        if pc_dot.count():
            pc_dot.click()
            page.wait_for_timeout(400)
            screen_pop = os.path.join(ARTIFACT_DIR, "verify_transparent_dots_pc_popover.png")
            page.screenshot(path=screen_pop, full_page=False)
            print("Captured verify_transparent_dots_pc_popover.png", flush=True)

        browser.close()
        print("ALL TRANSPARENCY VERIFICATIONS PASSED 100%!", flush=True)

if __name__ == "__main__":
    run()
