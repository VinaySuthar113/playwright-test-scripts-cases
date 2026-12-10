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
            
        await page.evaluate("""() => {
            window.Store.setTheme("dojo");
            window.refresh();
        }""")
        await page.wait_for_timeout(500)
        
        info = await page.evaluate("""() => {
            const profile = document.querySelector(".desktop-bento-tile--profile");
            const socialsWrap = profile ? profile.querySelector(".desktop-bento__socials") : null;
            const socialsSvgs = socialsWrap ? Array.from(socialsWrap.querySelectorAll("svg")) : [];
            
            const teleIcons = Array.from(document.querySelectorAll(".desktop-bento__tele-icon, .desktop-bento__snap-icon, .desktop-bento__arrow-pill"));
            
            return {
                profileBg: profile ? window.getComputedStyle(profile).backgroundColor : null,
                socialsWrapBg: socialsWrap ? window.getComputedStyle(socialsWrap).backgroundColor : null,
                socialsWrapFilter: socialsWrap ? window.getComputedStyle(socialsWrap).backdropFilter : null,
                socialsColor: socialsWrap ? window.getComputedStyle(socialsWrap).color : null,
                svgs: socialsSvgs.map(s => ({
                    color: window.getComputedStyle(s).color,
                    fill: window.getComputedStyle(s).fill
                })),
                tiles: teleIcons.map(t => ({
                    cls: t.className,
                    bg: window.getComputedStyle(t).backgroundColor,
                    color: window.getComputedStyle(t).color,
                    svgColor: t.querySelector("svg") ? window.getComputedStyle(t.querySelector("svg")).color : null,
                    svgFill: t.querySelector("svg") ? window.getComputedStyle(t.querySelector("svg")).fill : null
                }))
            };
        }""")
        print("Dojo computed icons info:", info)
        await browser.close()

asyncio.run(inspect())
