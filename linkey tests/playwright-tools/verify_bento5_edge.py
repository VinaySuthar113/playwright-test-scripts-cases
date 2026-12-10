import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # Click the desktop toggle button in the preview-rail header
        # The button has data-action="toggle-preview-mode" or data-mode="desktop" or .preview-rail__toggle-btn
        await page.evaluate("""() => {
            const btn = document.querySelector('.preview-rail__toggle-btn[data-mode=\"desktop\"], [data-action=\"toggle-preview-mode\"][data-mode=\"desktop\"], button[title*=\"Desktop\"], .preview-rail__toggle button:last-child');
            if (btn) {
                btn.click();
            } else if (window.Store) {
                window.Store.set('previewMode', 'desktop');
            }
        }""")
        await page.wait_for_timeout(1500)

        # Take screenshot of the desktop preview
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_desktop_view.png")
        print("Captured desktop view screenshot.")

        await browser.close()

asyncio.run(run())
