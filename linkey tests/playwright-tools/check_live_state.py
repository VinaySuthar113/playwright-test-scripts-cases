import asyncio
from playwright.async_api import async_playwright

async def check():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel='msedge', headless=True)
        page = await browser.new_page()
        await page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
        await page.wait_for_timeout(500)
        
        info = await page.evaluate('''() => {
            const S = window.S;
            return {
                theme: S.state.profile.theme,
                links: S.state.links
            };
        }''')
        print('Live state:', info)
        await browser.close()

asyncio.run(check())
