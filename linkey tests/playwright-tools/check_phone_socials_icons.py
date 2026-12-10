import asyncio
from playwright.async_api import async_playwright

THEMES = [
    'bubblegum', 'art_gallery', 'hadalpelagic', 'gray_waves',
    'bistro', 'gameboy', 'aoshi', 'rave', 'checkmate',
    'dojo', 'aesthetic', 'runner', 'dark_ember', 'golden_hour',
    'sakura', 'shadow_realm'
]

async def check_phone_and_bento():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1280, "height": 800})
        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(500)
        
        # Check Phone preview first
        btn_phone = await page.query_selector('button[data-action="set-preview-device"][data-device="mobile"]')
        if btn_phone:
            await btn_phone.click()
            await page.wait_for_timeout(400)
            
        print("=== PHONE PREVIEW SOCIALS & ICONS ===")
        for theme in ['dojo', 'aesthetic', 'gameboy', 'checkmate', 'bistro', 'aoshi', 'rave']:
            await page.evaluate(f"""() => {{
                window.Store.setTheme("{theme}");
                window.refresh();
            }}""")
            await page.wait_for_timeout(300)
            info = await page.evaluate("""() => {
                const phoneSocials = document.querySelector(".phone__socials");
                const phoneLink = document.querySelector(".phone__link");
                const phoneIcon = document.querySelector(".phone__link-icon, .phone__link-thumb-fallback");
                return {
                    socialsColor: phoneSocials ? window.getComputedStyle(phoneSocials.querySelector("svg") || phoneSocials).color : null,
                    linkColor: phoneLink ? window.getComputedStyle(phoneLink).color : null,
                    linkBg: phoneLink ? window.getComputedStyle(phoneLink).backgroundColor : null,
                    iconColor: phoneIcon ? window.getComputedStyle(phoneIcon).color : null,
                    iconBg: phoneIcon ? window.getComputedStyle(phoneIcon).backgroundColor : null
                };
            }""")
            print(f"Phone {theme:12}: socials={info['socialsColor']:20} linkBg={info['linkBg']:22} linkColor={info['linkColor']:20} iconColor={info['iconColor']}")

        await browser.close()

asyncio.run(check_phone_and_bento())
