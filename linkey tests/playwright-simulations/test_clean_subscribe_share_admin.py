import http.server
import socketserver
import threading
import functools
import os
import sys
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey"
OUT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch"

class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass

def start_server():
    handler = functools.partial(QuietHandler, directory=ROOT)
    httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
    port = httpd.server_address[1]
    t = threading.Thread(target=httpd.serve_forever, daemon=True)
    t.start()
    return httpd, port

def main():
    httpd, port = start_server()
    base = f"http://127.0.0.1:{port}"
    print(f"Serving {ROOT} on {base}")
    errors = []
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(channel="msedge", headless=True)
            # 1. Desktop flow as default owner (vinaysuthar113@gmail.com)
            ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            page = ctx.new_page()
            page.on("pageerror", lambda err: errors.append(f"PAGEERROR: {err}"))

            page.goto(f"{base}/#/links", wait_until="networkidle")
            page.wait_for_selector(".sidebar", timeout=8000)
            # Wait briefly for onboarding tour if triggered, then skip cleanly
            try:
                skip_btn = page.wait_for_selector("[data-tour-action='skip']", timeout=2500)
                if skip_btn:
                    skip_btn.click()
                    page.wait_for_timeout(200)
            except Exception:
                pass

            # Assert Super Admin link visible in sidebar for vinaysuthar113@gmail.com
            sidebar_admin = page.locator('.sidebar [data-route="admin"]')
            assert sidebar_admin.count() == 1, f"Expected Super Admin in sidebar, got {sidebar_admin.count()}"
            assert "Super Admin" in sidebar_admin.inner_text()

            # Assert phone preview shows Subscribe and Share pills without clipping/zero bounds
            phone_sub = page.locator('.phone [data-action="open-subscribe-modal"]')
            phone_share = page.locator('.phone [data-action="open-share-modal"]')
            assert phone_sub.count() == 1 and phone_sub.is_visible(), "Phone preview Subscribe button missing/hidden"
            assert phone_share.count() == 1 and phone_share.is_visible(), "Phone preview Share button missing/hidden"
            sub_box = phone_sub.bounding_box()
            share_box = phone_share.bounding_box()
            assert sub_box["width"] > 40 and share_box["width"] >= 26, f"Bad button bounds: {sub_box}, {share_box}"
            assert sub_box["x"] + sub_box["width"] < share_box["x"], "Subscribe and Share buttons overlap!"

            # Click Phone preview Share button -> Linktree Share Modal opens
            phone_share.click()
            page.wait_for_selector(".lt-share-card", timeout=5000)
            assert page.locator(".lt-share-channels a").count() == 5, "Expected 5 share channel buttons"
            assert page.locator(".lt-share-card__qr svg").count() == 1, "Expected QR SVG in share modal"
            page.locator('.modal [data-action="close-modal"]').click()
            page.wait_for_timeout(150)

            # Switch to Audience -> must have 0 pre-filled / Maya subscribers!
            page.locator('.sidebar [data-route="audience"]').click()
            page.wait_for_selector(".empty", timeout=5000)
            aud_text = page.locator(".main").inner_text()
            assert "Maya Kapoor" not in aud_text and "maya@studio.co" not in aud_text, "Found fake Maya subscriber!"
            assert "No contacts yet" in aud_text, "Audience should show empty state initially"

            # Check Insight -> must be 0, not 1,240 clicks or $486 revenue
            page.locator('.sidebar [data-route="insight"]').click()
            page.wait_for_selector(".stat", timeout=5000)
            ins_text = page.locator(".main").inner_text()
            assert "1,240" not in ins_text and "8,420" not in ins_text and "486" not in ins_text, f"Found fake stats in Insight: {ins_text[:200]}"

            # Check Products / Notifications -> 0 pre-filled
            notif_state = page.evaluate("() => ({ n: Store.state.notifications.length, p: Store.state.products.length, s: Store.state.shortLinks.length, r: Store.state.customThemeRequests.length })")
            assert notif_state == {"n": 0, "p": 0, "s": 0, "r": 0}, f"Non-zero default arrays: {notif_state}"

            # Navigate to Super Admin via sidebar -> Console opens cleanly
            page.locator('.sidebar [data-route="admin"]').click()
            page.wait_for_timeout(200)
            admin_text = page.locator(".main").inner_text()
            assert "Access Restricted" not in admin_text and ("Super Admin" in admin_text or "Platform" in admin_text), f"Admin page unexpectedly denied: {admin_text[:200]}"

            # Switch to Links -> Desktop Preview -> check top bar Subscribe & Share
            page.goto(f"{base}/#/links", wait_until="networkidle")
            page.wait_for_selector('[data-action="set-preview-device"][data-device="desktop"]', timeout=5000)
            page.screenshot(path=os.path.join(OUT_DIR, "e2e_links_phone_preview.png"))
            page.locator('[data-action="set-preview-device"][data-device="desktop"]').click()
            page.wait_for_selector(".bio-top-bar--desktop", timeout=5000)
            pc_sub = page.locator('.bio-top-bar--desktop [data-action="open-subscribe-modal"]')
            pc_share = page.locator('.bio-top-bar--desktop [data-action="open-share-modal"]')
            assert pc_sub.is_visible() and pc_share.is_visible(), "Desktop preview top bar buttons not visible"

            # Open Subscribe Modal from Desktop Preview -> verify textfield anti-tiling + subscribe a fan
            pc_sub.click()
            page.wait_for_selector("#f-sub-email", timeout=5000)
            tf_check = page.evaluate("""() => {
              const el = document.getElementById('f-sub-email');
              el.style.backgroundImage = 'url("data:image/svg+xml,<svg xmlns=\\"http://www.w3.org/2000/svg\\" width=\\"24\\" height=\\"24\\"><rect width=\\"24\\" height=\\"24\\" fill=\\"green\\"/></svg>")';
              const cs = getComputedStyle(el);
              return { bgRepeat: cs.backgroundRepeat, bgPos: cs.backgroundPosition, padRight: cs.paddingRight };
            }""")
            assert tf_check["bgRepeat"] == "no-repeat", f"Email textfield tiled icon! {tf_check}"
            assert tf_check["padRight"] == "38px", f"Expected right padding clearance on email input: {tf_check}"
            page.fill("#f-sub-email", "e2e.fan@example.com")
            page.fill("#f-sub-name", "E2E Fan")
            page.locator('.lt-sub-submit').click()
            page.wait_for_selector(".lt-sub-success", timeout=5000)
            page.locator('.lt-sub-success [data-action="close-modal"]').click()
            page.wait_for_timeout(150)

            page.locator('.sidebar [data-route="audience"]').click()
            page.wait_for_timeout(150)
            assert "e2e.fan@example.com" in page.locator(".main").inner_text(), "Subscribed fan did not appear in Audience!"

            # Live public bio page (Desktop + Mobile viewports)
            page.goto(f"{base}/#/u/sample-billieeilish", wait_until="networkidle")
            page.wait_for_selector(".bio-page__desktop-view .bio-top-bar--desktop", timeout=8000)
            assert page.locator('.bio-page__desktop-view [data-action="open-subscribe-modal"]').is_visible()
            assert page.locator('.bio-page__desktop-view [data-action="open-share-modal"]').is_visible()
            page.screenshot(path=os.path.join(OUT_DIR, "e2e_desktop_bio_topbar.png"))

            # Mobile viewport live bio check
            mob_ctx = browser.new_context(viewport={"width": 390, "height": 844})
            mob_page = mob_ctx.new_page()
            mob_page.goto(f"{base}/#/u/sample-billieeilish", wait_until="networkidle")
            mob_page.wait_for_selector(".bio-page__mobile-view .bio-top-bar--mobile", timeout=8000)
            m_sub = mob_page.locator('.bio-page__mobile-view [data-action="open-subscribe-modal"]')
            m_share = mob_page.locator('.bio-page__mobile-view [data-action="open-share-modal"]')
            assert m_sub.is_visible() and m_share.is_visible()
            mob_page.screenshot(path=os.path.join(OUT_DIR, "e2e_mobile_bio_topbar.png"))
            m_share.click()
            mob_page.wait_for_selector(".lt-share-card", timeout=5000)
            mob_page.wait_for_timeout(250)
            mob_page.screenshot(path=os.path.join(OUT_DIR, "e2e_mobile_share_modal.png"))
            mob_ctx.close()

            # 2. Non-admin user check: sign up a different email -> sidebar & admin page denied!
            non_ctx = browser.new_context(viewport={"width": 1440, "height": 900})
            non_page = non_ctx.new_page()
            non_page.goto(f"{base}/#/links", wait_until="networkidle")
            non_page.evaluate("""() => {
              const r1 = Store.adoptProviderUser({ id: "google:clone123", email: "clone@gmail.com", name: "Vinay Clone" });
              const r2 = Store.completeSetup({ handle: "vinay.clone", name: "Vinay Clone", bio: "Test" });
              if (!r1.ok || !r2.ok) throw new Error(JSON.stringify({ r1, r2 }));
            }""")
            non_page.reload(wait_until="networkidle")
            non_page.wait_for_selector(".sidebar", timeout=5000)
            assert non_page.locator('.sidebar [data-route="admin"]').count() == 0, "Non-owner email should NOT see Super Admin in sidebar!"
            non_page.goto(f"{base}/#/admin", wait_until="networkidle")
            non_page.wait_for_selector(".admin-denied-page", timeout=5000)
            assert "Access Restricted" in non_page.locator(".main").inner_text()

            # Toggle showSubscribe off -> hides Subscribe button while preserving Share
            non_page.goto(f"{base}/#/settings", wait_until="networkidle")
            non_page.wait_for_selector('[data-action="toggle-setting"][data-key="showSubscribe"]', timeout=5000)
            non_page.locator('[data-action="toggle-setting"][data-key="showSubscribe"]').click()
            non_page.goto(f"{base}/#/links", wait_until="networkidle")
            non_page.wait_for_selector('.phone', timeout=5000)
            assert non_page.locator('.phone [data-action="open-subscribe-modal"]').count() == 0, "Subscribe should be hidden when toggled off"
            assert non_page.locator('.phone [data-action="open-share-modal"]').count() == 1, "Share should remain visible when Subscribe is off"
            non_ctx.close()

            assert len(errors) == 0, f"Browser page errors: {errors}"
            print("PLAYWRIGHT E2E VERIFICATION PASSED: all assertions green, 0 page errors!")
            browser.close()
    finally:
        httpd.shutdown()

if __name__ == "__main__":
    main()
