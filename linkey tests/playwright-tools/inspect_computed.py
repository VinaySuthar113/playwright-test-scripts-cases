import asyncio
from playwright.async_api import async_playwright

async def inspect():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page()
        await page.goto("http://127.0.0.1:5200/#/links")
        
        # Toggle desktop
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(500)
            
        tile_art = await page.query_selector('.desktop-bento-tile--art')
        if tile_art:
            style = await tile_art.get_attribute("style")
            print("tile0 style:", style)
            computed_bg = await page.evaluate("(el) => window.getComputedStyle(el).backgroundImage", tile_art)
            print("tile0 computed backgroundImage:", computed_bg)
            computed_color = await page.evaluate("(el) => window.getComputedStyle(el).backgroundColor", tile_art)
            print("tile0 computed backgroundColor:", computed_color)
        else:
            print("tile_art not found!")
        await browser.close()

asyncio.run(inspect())
