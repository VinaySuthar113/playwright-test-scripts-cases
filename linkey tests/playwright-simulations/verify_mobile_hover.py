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
          localStorage.setItem("linkey_tour_seen", "1");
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
            innerW: Math.round(document.querySelector(".bio-page__mobile-view .bio-page__inner")?.getBoundingClientRect().width || 0),
            avatar: Math.round(av?.getBoundingClientRect().width || 0),
            nameFont: nm ? parseFloat(getComputedStyle(nm).fontSize) : 0,
            bioFont: bio ? parseFloat(getComputedStyle(bio).fontSize) : 0,
            socialSvg: Math.round(soc?.getBoundingClientRect().width || 0),
            linkW: Math.round(lnk?.getBoundingClientRect().width || 0),
            linkH: Math.round(lnk?.getBoundingClientRect().height || 0),
            linkFont: txt ? parseFloat(getComputedStyle(txt).fontSize) : 0,
            thumb: Math.round(thm?.getBoundingClientRect().width || 0),
            dotsFont: dts ? parseFloat(getComputedStyle(dts).fontSize) : 0,
            noHorizOverflow: document.documentElement.scrollWidth <= window.innerWidth
          };
        }""")
        print("MOBILE_SIZES_AFTER:", json.dumps(mobile_sizes))
        assert mobile_sizes["avatar"] >= 110, f"Avatar too small: {mobile_sizes}"
        assert mobile_sizes["nameFont"] >= 22, f"Name font too small: {mobile_sizes}"
        assert mobile_sizes["bioFont"] >= 15, f"Bio font too small: {mobile_sizes}"
        assert mobile_sizes["socialSvg"] >= 22, f"Social icon too small: {mobile_sizes}"
        assert mobile_sizes["linkH"] >= 62, f"Link button height too small: {mobile_sizes}"
        assert mobile_sizes["linkW"] >= 330, f"Link width too narrow on 384px: {mobile_sizes}"
        assert mobile_sizes["linkFont"] >= 16, f"Link font too small: {mobile_sizes}"
        assert mobile_sizes["thumb"] >= 36, f"Thumb/glyph too small: {mobile_sizes}"
        assert mobile_sizes["noHorizOverflow"], f"Horizontal overflow detected: {mobile_sizes}"

        # 2. Switch to desktop viewport to test ALL 5 hover effects on .phone__link (#/links)
        await mpage.set_viewport_size({"width": 1280, "height": 860})
        await mpage.evaluate("location.hash = '#/links'")
        await mpage.wait_for_timeout(1000)
        await mpage.evaluate("document.getElementById('linkey-tour-overlay')?.remove()")

        hover_phone = {}
        for eff in ["lift", "shimmer", "pop", "glow", "none"]:
            await mpage.evaluate(f"document.querySelector('.phone')?.setAttribute('data-btn-effect', '{eff}')")
            await mpage.wait_for_timeout(80)
            await mpage.locator(".phone__link").first.hover()
            await mpage.wait_for_timeout(450)
            st = await mpage.evaluate("""() => {
              const l = document.querySelector(".phone__link");
              const cs = getComputedStyle(l);
              const aft = getComputedStyle(l, "::after");
              return { transform: cs.transform, boxShadow: cs.boxShadow, afterLeft: aft.left, afterContent: aft.content };
            }""")
            hover_phone[eff] = st
            await mpage.mouse.move(10, 10)
            await mpage.wait_for_timeout(120)

        print("HOVER_PHONE_AFTER:", json.dumps(hover_phone))
        assert hover_phone["lift"]["transform"] == "matrix(1, 0, 0, 1, 0, -4)", f"Lift wrong: {hover_phone['lift']}"
        assert hover_phone["shimmer"]["transform"] == "none" and hover_phone["shimmer"]["afterContent"] == '""', f"Shimmer wrong: {hover_phone['shimmer']}"
        assert hover_phone["pop"]["transform"] == "matrix(1.045, 0, 0, 1.045, 0, 0)", f"Pop wrong: {hover_phone['pop']}"
        assert hover_phone["glow"]["transform"] == "none" and "255, 80, 0" in hover_phone["glow"]["boxShadow"], f"Glow wrong: {hover_phone['glow']}"
        assert hover_phone["none"]["transform"] == "none" and hover_phone["none"]["boxShadow"] == "none", f"None wrong: {hover_phone['none']}"

        # 3. Verify hover effects on PC preview Bento tiles (#/links in desktop preview mode or #/u/sample-kurzgesagt)
        await mpage.goto("http://localhost:8080/#/u/sample-kurzgesagt", wait_until="domcontentloaded")
        await mpage.wait_for_timeout(1000)
        hover_bento = {}
        for eff in ["lift", "shimmer", "pop", "glow", "none"]:
            await mpage.evaluate(f"document.querySelector('.desktop-tablet-mockup')?.setAttribute('data-btn-effect', '{eff}')")
            await mpage.wait_for_timeout(80)
            await mpage.locator(".desktop-bento-tile:not(.desktop-bento-tile--profile)").first.hover()
            await mpage.wait_for_timeout(450)
            st = await mpage.evaluate("""() => {
              const l = document.querySelector(".desktop-bento-tile:not(.desktop-bento-tile--profile)");
              const cs = getComputedStyle(l);
              const aft = getComputedStyle(l, "::after");
              return { transform: cs.transform, boxShadow: cs.boxShadow, afterContent: aft.content };
            }""")
            hover_bento[eff] = st
            await mpage.mouse.move(10, 10)
            await mpage.wait_for_timeout(120)

        print("HOVER_BENTO_AFTER:", json.dumps(hover_bento))
        assert hover_bento["lift"]["transform"] == "matrix(1, 0, 0, 1, 0, -4)", f"Bento Lift wrong: {hover_bento['lift']}"
        assert hover_bento["shimmer"]["transform"] == "none" and hover_bento["shimmer"]["afterContent"] == '""', f"Bento Shimmer wrong: {hover_bento['shimmer']}"
        assert hover_bento["pop"]["transform"] == "matrix(1.045, 0, 0, 1.045, 0, 0)", f"Bento Pop wrong: {hover_bento['pop']}"
        assert hover_bento["glow"]["transform"] == "none" and "255, 80, 0" in hover_bento["glow"]["boxShadow"], f"Bento Glow wrong: {hover_bento['glow']}"
        assert hover_bento["none"]["transform"] == "none", f"Bento None wrong: {hover_bento['none']}"

        await browser.close()
        print("MOBILE_SCALE_AND_HOVER_OK")

asyncio.run(main())
