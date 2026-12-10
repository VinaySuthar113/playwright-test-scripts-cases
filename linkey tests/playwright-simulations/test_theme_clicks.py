import os
import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey"
PORT = 5220
ARTIFACTS = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=ROOT, **kwargs)

    def log_message(self, format, *args):
        pass

def start_server():
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), Handler) as httpd:
        httpd.serve_forever()

server_thread = threading.Thread(target=start_server, daemon=True)
server_thread.start()
time.sleep(1)

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True, channel="msedge")
    desktop = browser.new_context(viewport={"width": 1440, "height": 900})
    page = desktop.new_page()
    page.goto(f"http://127.0.0.1:{PORT}/#/customize", wait_until="networkidle")
    page.wait_for_timeout(800)

    # Test themes
    themes = ['hadalpelagic', 'checkmate', 'dojo', 'dark_ember', 'bistro', 'rave', 'aoshi']
    for th in themes:
        card = page.query_selector(f'div[data-action="set-theme"][data-theme="{th}"]')
        if card:
            card.click()
            page.wait_for_timeout(600)
            phone = page.query_selector(".phone, .preview-phone-figma")
            if phone:
                phone.screenshot(path=os.path.join(ARTIFACTS, f"qa_click_preview_{th}.png"))
                print(f"Captured click preview for {th}")

    # Test Curated tab themes
    curated_btn = page.query_selector('button[data-subtab="curated"]')
    if curated_btn:
        curated_btn.click()
        page.wait_for_timeout(600)
        for cur in ['gameboy', 'shadow_realm']:
            card = page.query_selector(f'div[data-action="set-theme"][data-theme="{cur}"]')
            if card:
                card.click()
                page.wait_for_timeout(600)
                phone = page.query_selector(".phone, .preview-phone-figma")
                if phone:
                    phone.screenshot(path=os.path.join(ARTIFACTS, f"qa_click_preview_{cur}.png"))
                    print(f"Captured click preview for {cur}")

    browser.close()
print("Done clicking themes!")
