import asyncio
import json
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\jamie_fixed.png"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900})
        page = await ctx.new_page()

        await page.goto("http://localhost:8080/#/u/sample-jamieoliver", wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)
        jamie = await page.evaluate("""() => {
          const socSvg = document.querySelector(".desktop-grid__socials svg");
          const cardIconSvg = document.querySelector(".desktop-grid-card__icon svg");
          const cardArrowSvg = document.querySelector(".desktop-grid-card__arrow svg");
          const bio = document.querySelector(".desktop-grid__bio");
          return {
            socSvgW: socSvg ? Math.round(socSvg.getBoundingClientRect().width) : 0,
            cardIconW: cardIconSvg ? Math.round(cardIconSvg.getBoundingClientRect().width) : 0,
            cardArrowW: cardArrowSvg ? Math.round(cardArrowSvg.getBoundingClientRect().width) : 0,
            bioText: bio ? bio.textContent.trim() : ""
          };
        }""")
        print("JAMIE_GRID_CHECKS:", json.dumps(jamie))
        assert jamie["socSvgW"] >= 20, f"Grid social SVG still small: {jamie}"
        assert jamie["cardIconW"] >= 18, f"Grid card icon still small: {jamie}"
        assert jamie["cardArrowW"] >= 15, f"Grid card arrow still small: {jamie}"
        assert "20 Minute Meals" in jamie["bioText"], f"Wrong bio text: {jamie}"
        await page.screenshot(path=OUT, full_page=True)

        await page.goto("http://localhost:8080/#/u/sample-billieeilish", wait_until="domcontentloaded")
        await page.wait_for_timeout(1000)
        billie = await page.evaluate("""() => {
          const socSvg = document.querySelector(".desktop-bento__socials svg");
          const teleSvg = document.querySelector(".desktop-bento__tele-icon svg");
          const bio = document.querySelector(".desktop-bento__bio");
          return {
            socSvgW: socSvg ? Math.round(socSvg.getBoundingClientRect().width) : 0,
            teleSvgW: teleSvg ? Math.round(teleSvg.getBoundingClientRect().width) : 0,
            bioText: bio ? bio.textContent.trim() : ""
          };
        }""")
        print("BILLIE_BENTO_CHECKS:", json.dumps(billie))
        assert billie["socSvgW"] >= 18, f"Bento social SVG still small: {billie}"
        assert "HIT ME HARD AND SOFT" in billie["bioText"], f"Wrong bio text: {billie}"

        await browser.close()
        print("PC_ICONS_AND_BIO_OK")

asyncio.run(main())
