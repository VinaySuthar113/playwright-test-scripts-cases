import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(600)
            
        html = await page.evaluate("""() => {
            const S = window.Store;
            S.state.links.forEach(l => { delete l.thumbnail; l.thumbnail = ''; });
            window.refresh();
            const slot1 = document.querySelector('.desktop-bento-tile--art');
            return slot1 ? slot1.outerHTML : 'NO_ART_TILE';
        }""")
        print("Slot 1 HTML:", html)
        await browser.close()

asyncio.run(inspect())
