"""
Responsive verification screenshots via Playwright.
Takes screenshots at multiple viewports on the Earning, Links, and Customize pages.
"""
import asyncio
import os
import sys

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
BASE_URL = "http://127.0.0.1:5200"

async def screenshot_all():
    try:
        from playwright.async_api import async_playwright
    except ImportError:
        print("[ERR] playwright not installed")
        return

    viewports = [
        {"name": "1280_desktop", "width": 1280, "height": 800},
        {"name": "1024_laptop",  "width": 1024, "height": 768},
        {"name": "900_threshold","width": 900,  "height": 700},
        {"name": "768_tablet",   "width": 768,  "height": 900},
        {"name": "640_phone_lg", "width": 640,  "height": 900},
        {"name": "390_iphone",   "width": 390,  "height": 844},
    ]

    pages_to_test = [
        {"hash": "#earn",      "slug": "earn"},
        {"hash": "#links",     "slug": "links"},
        {"hash": "#customize", "slug": "customize"},
        {"hash": "#insights",  "slug": "insights"},
    ]

    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)

        for vp in viewports:
            context = await browser.new_context(
                viewport={"width": vp["width"], "height": vp["height"]},
                device_scale_factor=1
            )
            page = await context.new_page()

            for pg in pages_to_test:
                url = f"{BASE_URL}/{pg['hash']}"
                try:
                    await page.goto(url, wait_until="networkidle", timeout=10000)
                    await page.wait_for_timeout(600)
                    fn = f"rv2_{pg['slug']}_{vp['name']}.png"
                    path = os.path.join(ARTIFACT_DIR, fn)
                    await page.screenshot(path=path, full_page=False)
                    print(f"[OK] {fn}")
                except Exception as e:
                    print(f"[ERR] {pg['slug']} @ {vp['name']}: {e}")

            await context.close()

        await browser.close()
        print("[DONE] All screenshots taken.")

asyncio.run(screenshot_all())
