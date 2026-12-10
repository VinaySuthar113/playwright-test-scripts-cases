import os
import sys
import time
from playwright.sync_api import sync_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

def verify():
    failed_requests = []
    
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        context = browser.new_context(viewport={"width": 1440, "height": 950})
        page = context.new_page()

        # Monitor 404s on images
        page.on("requestfailed", lambda req: failed_requests.append(req.url))
        page.on("response", lambda res: failed_requests.append(res.url) if res.status == 404 and "themes" in res.url else None)

        print("1. Opening Customize page...", flush=True)
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(800)

        # 1. Switch to Hadalpelagic
        print("2. Selecting Hadalpelagic theme...", flush=True)
        card_hadal = page.locator('.theme-card-figma[data-theme="hadalpelagic"]')
        card_hadal.scroll_into_view_if_needed()
        card_hadal.dispatch_event('click')
        page.wait_for_timeout(1000)

        # Check phone preview styles
        phone_style = page.evaluate("""() => {
            const el = document.querySelector('.phone');
            const comp = window.getComputedStyle(el);
            const wa = document.querySelector('.desktop-bento-tile--whatsapp') || document.querySelector('.phone__link');
            const waComp = wa ? window.getComputedStyle(wa) : null;
            return {
                bgImage: comp.backgroundImage,
                bgColor: comp.backgroundColor,
                waBg: waComp ? waComp.backgroundColor : null,
                waBgImage: waComp ? waComp.backgroundImage : null
            };
        }""")
        print("Hadalpelagic styles:", phone_style, flush=True)
        assert "hadalpelagic_bg.png" not in phone_style["bgImage"], "hadalpelagic_bg.png must not be present!"
        assert phone_style["waBg"] != "rgb(37, 211, 102)", "WhatsApp must not be solid green!"

        screen_hadal = os.path.join(ARTIFACT_DIR, "verify_hadalpelagic_pure_procedural.png")
        page.screenshot(path=screen_hadal, full_page=False)
        print("Saved verify_hadalpelagic_pure_procedural.png", flush=True)

        # 2. Switch to Art Gallery
        print("3. Selecting Art Gallery theme...", flush=True)
        card_art = page.locator('.theme-card-figma[data-theme="art_gallery"]')
        card_art.scroll_into_view_if_needed()
        card_art.dispatch_event('click')
        page.wait_for_timeout(1000)

        art_style = page.evaluate("""() => {
            const el = document.querySelector('.phone');
            const comp = window.getComputedStyle(el);
            const wa = document.querySelector('.desktop-bento-tile--whatsapp');
            const waComp = wa ? window.getComputedStyle(wa) : null;
            return {
                bgImage: comp.backgroundImage,
                bgColor: comp.backgroundColor,
                waBg: waComp ? waComp.backgroundColor : null,
                waBorder: waComp ? waComp.borderColor : null
            };
        }""")
        print("Art Gallery styles:", art_style, flush=True)
        assert "art_gallery_bg.png" not in art_style["bgImage"], "art_gallery_bg.png must not be present!"
        assert art_style["waBg"] != "rgb(37, 211, 102)", "WhatsApp must not be solid green!"

        screen_art = os.path.join(ARTIFACT_DIR, "verify_art_gallery_pure_procedural.png")
        page.screenshot(path=screen_art, full_page=False)
        print("Saved verify_art_gallery_pure_procedural.png", flush=True)

        # 3. Check Desktop Bento / Tablet Preview
        print("4. Navigating to Preview page...", flush=True)
        page.goto("http://127.0.0.1:5200/#/preview", wait_until="networkidle")
        page.wait_for_timeout(1000)

        screen_preview = os.path.join(ARTIFACT_DIR, "verify_desktop_bento_no_green_wa.png")
        page.screenshot(path=screen_preview, full_page=False)
        print("Saved verify_desktop_bento_no_green_wa.png", flush=True)

        # Check for any 404s on theme images
        theme_404s = [u for u in failed_requests if "images/themes" in u]
        print(f"Theme 404 network errors: {len(theme_404s)}", flush=True)
        assert len(theme_404s) == 0, f"Found 404 requests for deleted theme images: {theme_404s}"

        browser.close()
        print("ALL PURITY AND INTEGRITY CHECKS PASSED 100%!", flush=True)

if __name__ == "__main__":
    verify()
