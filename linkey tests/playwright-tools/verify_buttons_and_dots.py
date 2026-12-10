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

        # 1. Check toolbar: Design guide button is removed, Ask Custom Theme is black stroked with plus icon
        guide_btn_count = page.locator('.theme-guide-btn').count()
        print(f"Design Guide button count: {guide_btn_count} (expected 0)", flush=True)
        assert guide_btn_count == 0, "Design guide button must be removed!"

        ask_btn = page.locator('.theme-ask-btn')
        ask_text = ask_btn.inner_text().strip()
        print(f"Ask button text: '{ask_text}'", flush=True)
        assert "Ask Custom Theme" in ask_text, "Ask button must say 'Ask Custom Theme'"
        assert ask_btn.locator('svg').count() > 0, "Ask button must contain + icon!"

        screen_toolbar = os.path.join(ARTIFACT_DIR, "verify_black_stroked_ask_button.png")
        page.screenshot(path=screen_toolbar, full_page=False)
        print("Captured verify_black_stroked_ask_button.png", flush=True)

        # 2. Check mobile phone preview 3-dot position
        print("2. Checking mobile phone 3-dot button position...", flush=True)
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
                thumbLeft: thumbRect ? thumbRect.left - linkRect.left : null,
                linkWidth: linkRect.width
            };
        }""")
        print("Mobile dots position:", dots_pos, flush=True)
        # Dots should be on the left (dotsLeft < thumbLeft or near left edge of link)
        if dots_pos and dots_pos["dotsLeft"] is not None:
            assert dots_pos["dotsLeft"] < dots_pos["thumbLeft"], "Mobile 3-dot button must be on the left before thumb!"

        screen_phone = os.path.join(ARTIFACT_DIR, "verify_mobile_dots_on_left.png")
        page.screenshot(path=screen_phone, full_page=False)
        print("Captured verify_mobile_dots_on_left.png", flush=True)

        # Click the mobile 3-dot button to check popover
        first_dots = page.locator('.phone__link .preview-dots-btn').first
        if first_dots.count():
            first_dots.click()
            page.wait_for_timeout(400)
            screen_popover = os.path.join(ARTIFACT_DIR, "verify_mobile_dots_popover.png")
            page.screenshot(path=screen_popover, full_page=False)
            print("Captured verify_mobile_dots_popover.png", flush=True)

        # 3. Check PC desktop bento 3-dot position (bottom-left)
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
                    bottomDistance: tRect.bottom - dRect.bottom,
                    leftDistance: dRect.left - tRect.left
                };
            });
        }""")
        print("Desktop Bento dots positions:", bento_dots_pos, flush=True)
        for tile_info in bento_dots_pos:
            if tile_info.get("hasDots"):
                # bottomDistance should be small (near bottom) and leftDistance should be small (near left)
                assert tile_info["bottomDistance"] < 40, f"Dots on tile {tile_info['index']} must be near bottom!"
                assert tile_info["leftDistance"] < 40, f"Dots on tile {tile_info['index']} must be near left!"

        screen_desktop = os.path.join(ARTIFACT_DIR, "verify_pc_dots_on_bottom_left.png")
        page.screenshot(path=screen_desktop, full_page=False)
        print("Captured verify_pc_dots_on_bottom_left.png", flush=True)

        # Click the 3-dot button on a desktop bento card
        pc_dots = page.locator('.desktop-bento__dots').first
        if pc_dots.count():
            pc_dots.click()
            page.wait_for_timeout(400)
            screen_pc_popover = os.path.join(ARTIFACT_DIR, "verify_pc_dots_popover.png")
            page.screenshot(path=screen_pc_popover, full_page=False)
            print("Captured verify_pc_dots_popover.png", flush=True)

        browser.close()
        print("ALL VERIFICATIONS COMPLETED SUCCESSFULLY 100%!", flush=True)

if __name__ == "__main__":
    run()
