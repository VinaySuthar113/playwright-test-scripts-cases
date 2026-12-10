import asyncio
import json
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
OUT = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\billie_fixed.png"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)
        ctx = await browser.new_context(viewport={"width": 1280, "height": 900})
        page = await ctx.new_page()
        await page.goto("http://localhost:8080/#/u/sample-billieeilish", wait_until="domcontentloaded")
        await page.wait_for_timeout(1800)

        res = await page.evaluate("""() => {
          const pill = document.querySelector(".bio-page__foot--desktop .bio-page__branding-pill");
          const pillText = pill ? pill.querySelector("span:not(.bio-page__branding-cta)") : null;
          const pillCta = pill ? pill.querySelector(".bio-page__branding-cta") : null;
          const pillMark = pill ? pill.querySelector(".brand-mark") : null;
          const artScrim = document.querySelector(".desktop-bento-tile--art:not(.desktop-bento-tile--video) .desktop-bento__art-scrim");
          const vidScrim = document.querySelector(".desktop-bento-tile--video .desktop-bento__video-scrim");
          const vidSub = document.querySelector(".desktop-bento-tile--video .desktop-bento__hero-sub");
          return {
            pillBg: pill ? getComputedStyle(pill).backgroundColor : null,
            pillOpacity: pill ? getComputedStyle(pill).opacity : null,
            pillTextColor: pillText ? getComputedStyle(pillText).color : null,
            pillText: pillText ? pillText.textContent.trim() : null,
            pillCtaColor: pillCta ? getComputedStyle(pillCta).color : null,
            pillMarkBg: pillMark ? getComputedStyle(pillMark).backgroundColor : null,
            artScrimBg: artScrim ? getComputedStyle(artScrim).backgroundImage : null,
            vidScrimBg: vidScrim ? getComputedStyle(vidScrim).backgroundImage : null,
            vidSubBg: vidSub ? getComputedStyle(vidSub).backgroundColor : null,
            vidSubColor: vidSub ? getComputedStyle(vidSub).color : null
          };
        }""")
        print("BILLIE_PC_CHECKS:", json.dumps(res))
        assert res["pillOpacity"] == "1", f"Pill opacity faded: {res}"
        assert res["pillTextColor"] == "rgb(17, 24, 39)", f"Pill text not dark: {res}"
        assert res["pillMarkBg"] == "rgb(17, 24, 39)", f"Pill mark not dark: {res}"
        assert "255, 255, 255" not in (res["artScrimBg"] or ""), f"Art scrim still white: {res}"
        assert "255, 255, 255" not in (res["vidScrimBg"] or ""), f"Video scrim still white: {res}"
        assert res["vidSubColor"] == "rgb(255, 255, 255)" and "0, 0, 0" in (res["vidSubBg"] or ""), f"Video sub contrast wrong: {res}"

        await page.screenshot(path=OUT, full_page=True)
        await browser.close()
        print("VISUAL_VERIFY_OK")

asyncio.run(main())
