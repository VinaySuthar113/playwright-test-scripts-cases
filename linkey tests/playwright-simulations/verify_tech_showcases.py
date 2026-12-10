import http.server, socketserver, threading, functools, os
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey"
OUT = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch"
HANDLES = [
    "sample-hemantpandey",
    "sample-techie007",
    "sample-naysy",
    "sample-uravgconsumer",
    "sample-mattwolfe",
    "sample-networkchuck",
    "sample-sonnysangha",
    "sample-striver",
    "sample-philipplackner",
    "sample-linustech",
    "sample-waveform",
    "sample-beebom",
]

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

httpd = socketserver.TCPServer(("127.0.0.1", 0), functools.partial(Q, directory=ROOT))
port = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()

errors = []
try:
    with sync_playwright() as p:
        b = p.chromium.launch(channel="msedge", headless=True)
        ctx = b.new_context(viewport={"width": 1360, "height": 900})
        page = ctx.new_page()
        page.on("pageerror", lambda e: errors.append(str(e)))
        for h in HANDLES:
            page.goto(f"http://127.0.0.1:{port}/#/u/{h}", wait_until="networkidle")
            page.wait_for_selector(".bio-page__desktop-view", timeout=8000)
            page.wait_for_timeout(150)
            broken = page.evaluate("""() => Array.from(document.querySelectorAll('.bio-page img')).filter(i => i.offsetParent !== null && i.naturalWidth === 0).map(i => i.src)""")
            assert len(broken) == 0, f"{h} broken images: {broken}"
            assert page.locator('.bio-page__desktop-view [data-action="open-subscribe-modal"]').is_visible()
            assert page.locator('.bio-page__desktop-view [data-action="open-share-modal"]').is_visible()
            if h in ("sample-sonnysangha", "sample-striver", "sample-linustech"):
                page.screenshot(path=os.path.join(OUT, f"verify_{h}.png"))
        assert len(errors) == 0, f"Page errors: {errors}"
        print("TECH_SHOWCASE_VERIFIED:", len(HANDLES))
        b.close()
finally:
    httpd.shutdown()
