import sys
import os
import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey"
PORT = 5218
ARTIFACTS = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, format, *args):
        pass # suppress server logs

def start_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        httpd.serve_forever()

server_thread = threading.Thread(target=start_server, daemon=True)
server_thread.start()
time.sleep(1)

print("Server started on port", PORT)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel="msedge")
    
    # 1. Desktop Viewport
    desktop = browser.new_context(viewport={"width": 1440, "height": 900})
    page = desktop.new_page()
    page.goto(f"http://127.0.0.1:{PORT}/#/customize", wait_until="networkidle")
    page.wait_for_timeout(1000)

    # Screenshot customizable tab
    page.screenshot(path=os.path.join(ARTIFACTS, "qa_verify_themes_customizable_desktop.png"), full_page=True)
    print("Saved qa_verify_themes_customizable_desktop.png")

    # Click Curated subtab
    curated_btn = page.query_selector('button[data-subtab="curated"]')
    if curated_btn:
        curated_btn.click()
        page.wait_for_timeout(600)
        page.screenshot(path=os.path.join(ARTIFACTS, "qa_verify_themes_curated_desktop.png"), full_page=True)
        print("Saved qa_verify_themes_curated_desktop.png")

    # Select themes and capture preview phone
    themes_to_test = [
        ("hadalpelagic", "hadalpelagic"),
        ("checkmate", "checkmate"),
        ("dojo", "dojo"),
        ("gameboy", "gameboy"),
        ("shadow_realm", "shadow_realm"),
        ("bistro", "bistro"),
        ("dark_ember", "dark_ember"),
        ("bubblegum", "bubblegum")
    ]

    for th_key, th_name in themes_to_test:
        page.evaluate(f"""() => {{
            if (window.Store && window.Store.setTheme) {{
                window.Store.setTheme('{th_key}');
                if (window.renderApp) window.renderApp();
            }}
        }}""")
        page.wait_for_timeout(600)
        phone = page.query_selector(".phone, .preview-phone-figma")
        if phone:
            phone.screenshot(path=os.path.join(ARTIFACTS, f"qa_verify_preview_{th_key}.png"))
            print(f"Saved qa_verify_preview_{th_key}.png")

    # 2. Mobile Viewport (iPhone 14)
    mobile = browser.new_context(viewport={"width": 390, "height": 844}, is_mobile=True, has_touch=True)
    mpage = mobile.new_page()
    mpage.goto(f"http://127.0.0.1:{PORT}/#/customize", wait_until="networkidle")
    mpage.wait_for_timeout(800)
    mpage.screenshot(path=os.path.join(ARTIFACTS, "qa_verify_customize_mobile.png"), full_page=True)
    print("Saved qa_verify_customize_mobile.png")

    # Mobile Links
    mpage.goto(f"http://127.0.0.1:{PORT}/#/links", wait_until="networkidle")
    mpage.wait_for_timeout(800)
    mpage.screenshot(path=os.path.join(ARTIFACTS, "qa_verify_links_mobile_clean.png"))
    print("Saved qa_verify_links_mobile_clean.png")

    browser.close()

print("All screenshots captured successfully!")
