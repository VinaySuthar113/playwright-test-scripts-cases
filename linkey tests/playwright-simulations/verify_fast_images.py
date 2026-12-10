import asyncio
import json
import time
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\billie_fast.png"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900})
        page = await ctx.new_page()

        t0 = time.perf_counter()
        await page.goto("http://localhost:8080/#/u/sample-billieeilish", wait_until="domcontentloaded")
        await page.wait_for_function("""() => {
          const imgs = Array.from(document.querySelectorAll('.desktop-bento__art-bg, .desktop-bento__video-bg'));
          return imgs.length >= 3 && imgs.every(im => im.complete && im.naturalWidth > 0);
        }""", timeout=5000)
        elapsed_ms = round((time.perf_counter() - t0) * 1000)

        imgs_info = await page.evaluate("""() => {
          return Array.from(document.querySelectorAll('.desktop-bento__art-bg, .desktop-bento__video-bg')).map(im => ({
            src: im.getAttribute('src'),
            complete: im.complete,
            w: im.naturalWidth,
            h: im.naturalHeight
          }));
        }""")
        print(f"IMAGES_READY_MS: {elapsed_ms}ms")
        print("IMGS_INFO:", json.dumps(imgs_info))
        assert elapsed_ms < 2500, f"Too slow: {elapsed_ms}ms"
        assert all(i["complete"] and i["w"] > 0 for i in imgs_info), f"Broken image: {imgs_info}"

        await page.screenshot(path=OUT, full_page=True)
        await browser.close()
        print("FAST_IMAGES_OK")

asyncio.run(main())
