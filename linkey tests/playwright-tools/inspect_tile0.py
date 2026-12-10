import asyncio
from playwright.async_api import async_playwright

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page()
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
        await page.wait_for_timeout(800)
        
        # inspect links in store
        links = await page.evaluate("() => window.S ? window.S.getLinks() : null")
        print("Links count:", len(links) if links else None)
        if links:
            for i, l in enumerate(links):
                print(f"Link {i}: id={l.get('id')} title={l.get('title')} thumb={l.get('thumbnail')}")
                
        # inspect HTML of .desktop-tablet-grid
        grid_html = await page.evaluate('() => { const g = document.querySelector(".desktop-tablet-grid"); return g ? g.outerHTML : "NO_GRID"; }')
        print("Grid HTML length:", len(grid_html))
        print("Grid HTML snippet:", grid_html[:1500])
        
        # inspect computed style of .desktop-bento-tile--art
        art_info = await page.evaluate('''() => {
            const el = document.querySelector(".desktop-bento-tile--art");
            if (!el) return "NO_ART_TILE";
            const cs = window.getComputedStyle(el);
            return {
                styleAttr: el.getAttribute("style"),
                computedBg: cs.backgroundImage,
                computedBgColor: cs.backgroundColor,
                innerHTML: el.innerHTML
            };
        }''')
        print("Art tile info:", art_info)
        await browser.close()

asyncio.run(main())
