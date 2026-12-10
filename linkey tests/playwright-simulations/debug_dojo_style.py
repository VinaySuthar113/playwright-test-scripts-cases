import os
import time
import threading
import http.server
import socketserver
from playwright.sync_api import sync_playwright

ROOT = r"C:\Users\Vinay Suthar\OneDrive\Documents\Default Project\linkey"
PORT = 5225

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
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    page.goto(f"http://127.0.0.1:{PORT}/#/customize", wait_until="networkidle")
    page.wait_for_timeout(800)

    # Click Dojo
    card = page.query_selector('div[data-action="set-theme"][data-theme="dojo"]')
    if card:
        card.click()
        page.wait_for_timeout(500)

    # Inspect CSS vars on phone and preview
    vars_info = page.evaluate("""() => {
        const phone = document.querySelector('.phone');
        if (!phone) return 'phone not found';
        const st = window.getComputedStyle(phone);
        return {
            inlineStyle: phone.getAttribute('style'),
            bgVar: st.getPropertyValue('--p-bg'),
            bgImgVar: st.getPropertyValue('--p-bg-image'),
            background: st.background,
            backgroundColor: st.backgroundColor,
            color: st.color
        };
    }""")
    print("Phone style info:", vars_info)
    browser.close()
