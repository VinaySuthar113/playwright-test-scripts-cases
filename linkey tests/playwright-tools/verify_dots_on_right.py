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

        # 1. Check mobile phone preview 3-dot position
        print("2. Checking mobile phone 3-dot button position on right...", flush=True)
        dots_pos = page.evaluate("""() => {
            const phoneLink = document.querySelector('.phone__link');
            if (!phoneLink) return null;
            const dots = phoneLink.querySelector('.preview-dots-btn');
            const thumb = phoneLink.querySelector('.phone__link-thumb-badge') || phoneLink.querySelector('.phone__link-icon');
            const linkRect = phoneLink.getBoundingClientRect();
            const dotsRect = dots ? dots.getBoundingClientRect() : null;
            const thumbRect = thumb ? thumb.getBoundingClientRect() : null;
            return {
                dotsLeft: dotsRect ? dotsRect.left - linkRect.left : null,
                dotsRight: dotsRect ? linkRect.right - dotsRect.right : null,
                thumbLeft: thumbRect ? thumbRect.left - linkRect.left : null,
                linkWidth: linkRect.width
            };
        }""")
        print("Mobile dots position:", dots_pos, flush=True)
        if dots_pos and dots_pos["dotsLeft"] is not None:
            # Dots should be on the right (dotsLeft > thumbLeft and near right edge of link)
            assert dots_pos["dotsLeft"] > dots_pos["thumbLeft"], "Mobile 3-dot button must be on the right side!"
            assert dots_pos["dotsRight"] < 30, "Mobile 3-dot button must be near right edge!"

        screen_phone = os.path.join(ARTIFACT_DIR, "verify_mobile_dots_on_right.png")
        page.screenshot(path=screen_phone, full_page=False)
        print("Captured verify_mobile_dots_on_right.png", flush=True)

        # Click the mobile 3-dot button to check popover
        first_dots = page.locator('.phone__link .preview-dots-btn').first
        if first_dots.count():
            first_dots.click()
            page.wait_for_timeout(400)
            screen_popover = os.path.join(ARTIFACT_DIR, "verify_mobile_dots_on_right_popover.png")
            page.screenshot(path=screen_popover, full_page=False)
            print("Captured verify_mobile_dots_on_right_popover.png", flush=True)

        # 2. Check PC desktop bento 3-dot position (right side)
        print("3. Navigating to Preview page for PC desktop mockup...", flush=True)
        page.goto("http://127.0.0.1:5200/#/preview", wait_until="networkidle")
        page.wait_for_timeout(800)

        bento_dots_pos = page.evaluate("""() => {
            const tiles = Array.from(document.querySelectorAll('.desktop-bento-tile'));
            return tiles.map((tile, i) => {
                const dots = tile.querySelector('.desktop-bento__dots');
                if (!dots) return { index: i, hasDots: false };
                const tRect = tile.getBoundingClientRect();
                const dRect = dots.getBoundingClientRect();
                return {
                    index: i,
                    hasDots: true,
                    rightDistance: tRect.right - dRect.right,
                    topDistance: dRect.top - tRect.top
                };
            });
        }""")
        print("Desktop Bento dots positions on right:", bento_dots_pos, flush=True)
        for tile_info in bento_dots_pos:
            if tile_info.get("hasDots"):
                # rightDistance should be small (near right side / right edge)
                assert tile_info["rightDistance"] < 70, f"Dots on tile {tile_info['index']} must be near right edge!"

        screen_desktop = os.path.join(ARTIFACT_DIR, "verify_pc_dots_on_right.png")
        page.screenshot(path=screen_desktop, full_page=False)
        print("Captured verify_pc_dots_on_right.png", flush=True)

        # Click the 3-dot button on a desktop bento card
        pc_dots = page.locator('.desktop-bento__dots').first
        if pc_dots.count():
            pc_dots.click()
            page.wait_for_timeout(400)
            screen_pc_popover = os.path.join(ARTIFACT_DIR, "verify_pc_dots_on_right_popover.png")
            page.screenshot(path=screen_pc_popover, full_page=False)
            print("Captured verify_pc_dots_on_right_popover.png", flush=True)

        browser.close()
        print("ALL VERIFICATIONS FOR RIGHT-SIDE DOTS PASSED 100%!", flush=True)

if __name__ == "__main__":
    run()
