import asyncio
from playwright.async_api import async_playwright

THEMES = [
    'bubblegum', 'art_gallery', 'hadalpelagic', 'gray_waves',
    'bistro', 'gameboy', 'aoshi', 'rave', 'checkmate',
    'dojo', 'aesthetic', 'runner', 'dark_ember', 'golden_hour',
    'sakura', 'shadow_realm'
]

async def inspect_all_themes():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        btn = await page.query_selector('button[data-action="set-preview-device"][data-device="desktop"]')
        if btn:
            await btn.click()
            await page.wait_for_timeout(600)
            
        results = {}
        for theme in THEMES:
            await page.evaluate(f"""() => {{
                window.Store.setTheme("{theme}");
                window.refresh();
            }}""")
            await page.wait_for_timeout(300)
            
            info = await page.evaluate("""() => {
                const profile = document.querySelector(".desktop-bento-tile--profile");
                const socialsWrap = profile ? profile.querySelector(".desktop-bento__socials") : null;
                const socialsSvgs = socialsWrap ? Array.from(socialsWrap.querySelectorAll("svg")) : [];
                
                // Let's also check link tile icons
                const linkIcon = document.querySelector(".desktop-bento-tile--bars .desktop-bento__tele-icon svg, .desktop-bento-tile--telegram .desktop-bento__tele-icon svg");
                const arrowPill = document.querySelector(".desktop-bento__arrow-pill svg");
                
                return {
                    profileBg: profile ? window.getComputedStyle(profile).backgroundColor : null,
                    cardFg: profile ? window.getComputedStyle(profile).color : null,
                    socialsSvgColor: socialsSvgs[0] ? window.getComputedStyle(socialsSvgs[0]).color : null,
                    socialsSvgFill: socialsSvgs[0] ? window.getComputedStyle(socialsSvgs[0]).fill : null,
                    linkIconColor: linkIcon ? window.getComputedStyle(linkIcon).color : null,
                    arrowPillColor: arrowPill ? window.getComputedStyle(arrowPill).color : null
                };
            }""")
            results[theme] = info
            
        for t, r in results.items():
            print(f"Theme {t:15}: profileBg={r['profileBg']:24} cardFg={r['cardFg']:20} socialsColor={r['socialsSvgColor']:20} linkIcon={r['linkIconColor']}")
            
        await browser.close()

asyncio.run(inspect_all_themes())
