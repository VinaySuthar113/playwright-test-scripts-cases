import asyncio
import json
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)

        # 1. Mobile 384x854 (Samsung A33 CSS viewport) on #/u/varshatest
        mctx = await browser.new_context(viewport={"width": 384, "height": 854})
        mpage = await mctx.new_page()
        await mpage.goto("http://localhost:8080/#/links", wait_until="domcontentloaded")
        await mpage.wait_for_timeout(1000)
        await mpage.evaluate("""() => {
          Store.signUp({ name: "Varsha Suthar", email: "varsha.test@example.com", handle: "varshatest" });
          Store.state.auth.onboarded = true;
          Store.setTheme("bubblegum");
          Store.setStyle({ wallpaperType: "fill", bgHex: "#49061d", font: "rubik", btnShape: "pill", btnRadius: "pill", bgTexture: "grid" });
          Store.state.links = [
            { id: "lnk_yt1", kind: "link", title: "YouTube", url: "https://youtube.com/@varsha", active: true, clicks: 0, views: 0 },
            { id: "lnk_fb1", kind: "link", title: "Facebook", url: "https://facebook.com/varsha", active: true, clicks: 0, views: 0 },
            { id: "lnk_ig1", kind: "social", platform: "instagram", title: "Instagram", url: "https://instagram.com/varsha", active: true }
          ];
          Store.commit();
          location.hash = "#/u/varshatest";
        }""")
        await mpage.wait_for_timeout(1000)
        mobile_sizes = await mpage.evaluate("""() => {
          const av = document.querySelector(".bio-page__mobile-view .bio-page__avatar");
          const nm = document.querySelector(".bio-page__mobile-view .bio-page__name");
          const bio = document.querySelector(".bio-page__mobile-view .bio-page__bio");
          const soc = document.querySelector(".bio-page__mobile-view .bio-page__socials svg");
          const lnk = document.querySelector(".bio-page__mobile-view .bio-link");
          const txt = document.querySelector(".bio-page__mobile-view .tile__title");
          const thm = document.querySelector(".bio-page__mobile-view .bio-link .tile__thumb, .bio-page__mobile-view .bio-link .tile__glyph");
          const dts = document.querySelector(".bio-page__mobile-view .bio-link__dots");
          return {
            innerW: document.querySelector(".bio-page__mobile-view .bio-page__inner")?.getBoundingClientRect().width,
            avatar: av ? av.getBoundingClientRect().width : null,
            nameFont: nm ? getComputedStyle(nm).fontSize : null,
            bioFont: bio ? getComputedStyle(bio).fontSize : null,
            socialSvg: soc ? soc.getBoundingClientRect().width : null,
            linkW: lnk ? lnk.getBoundingClientRect().width : null,
            linkH: lnk ? lnk.getBoundingClientRect().height : null,
            linkFont: txt ? getComputedStyle(txt).fontSize : null,
            thumb: thm ? thm.getBoundingClientRect().width : null,
            dotsFont: dts ? getComputedStyle(dts).fontSize : null
          };
        }""")
        print("MOBILE_SIZES:", json.dumps(mobile_sizes))

        # Test hover styles on mobile/bio-link and desktop links too
        # Check bio-link hover on desktop width (list mode) and phone preview on #/links (without reloading)
        await mpage.set_viewport_size({"width": 1280, "height": 860})
        await mpage.evaluate("() => { document.getElementById('linkey-tour-overlay')?.remove(); location.hash = '#/links'; }")
        await mpage.wait_for_timeout(1000)
        await mpage.evaluate("document.getElementById('linkey-tour-overlay')?.remove()")

        hover_results = {}
        for eff in ["lift", "shimmer", "pop", "glow", "none"]:
            await mpage.evaluate(f"() => {{ document.querySelector('.phone')?.setAttribute('data-btn-effect', '{eff}'); }}")
            await mpage.wait_for_timeout(100)
            await mpage.locator(".phone__link").first.hover()
            await mpage.wait_for_timeout(350)
            st = await mpage.evaluate("""() => {
              const l = document.querySelector(".phone__link");
              const cs = getComputedStyle(l);
              const aft = getComputedStyle(l, "::after");
              return { transform: cs.transform, boxShadow: cs.boxShadow, afterLeft: aft.left, afterContent: aft.content };
            }""")
            hover_results[eff] = st
            await mpage.mouse.move(10, 10)
        print("HOVER_PHONE:", json.dumps(hover_results))

        await browser.close()

asyncio.run(main())
