import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        await page.goto("http://127.0.0.1:5200/#/links")
        await page.wait_for_timeout(2000)

        info = await page.evaluate('''() => {
            const bellDot = document.querySelector('.sidebar__bell-badge');
            const activeNav = document.querySelector('.nav__item--active, .nav__subitem--active');
            const card = document.querySelector('.rail-cards-list .link-card, .link-card');
            const accentBar = document.querySelector('.link-card__accent-bar');
            const switchEl = document.querySelector('.switch[aria-checked="true"]');
            
            return {
                bellDot: bellDot ? window.getComputedStyle(bellDot).backgroundColor : null,
                activeNavBg: activeNav ? window.getComputedStyle(activeNav).backgroundColor : null,
                activeNavColor: activeNav ? window.getComputedStyle(activeNav).color : null,
                activeNavBorder: activeNav ? window.getComputedStyle(activeNav).borderColor : null,
                cardBorder: card ? window.getComputedStyle(card).borderColor : null,
                accentBar: accentBar ? window.getComputedStyle(accentBar).backgroundColor : null,
                switchBg: switchEl ? window.getComputedStyle(switchEl).backgroundColor : null
            };
        }''')
        print("DOM Colors:", info)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
