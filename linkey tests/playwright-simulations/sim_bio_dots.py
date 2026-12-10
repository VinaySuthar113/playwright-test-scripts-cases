import asyncio
import json
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)
        context = await browser.new_context(viewport={"width": 390, "height": 844})
        page = await context.new_page()

        # Navigate to app, seed a test creator profile with list links, then visit #/u/varshatest
        await page.goto("http://localhost:8080/#/links", wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)

        await page.evaluate("""() => {
          Store.signUp({ name: "Varsha Suthar", email: "varsha.test@example.com", handle: "varshatest" });
          Store.state.auth.onboarded = true;
          Store.setTheme("bubblegum");
          Store.setStyle({ wallpaperType: "fill", bgHex: "#49061d", font: "rubik", btnShape: "pill", btnRadius: "pill", bgTexture: "grid" });
          Store.state.links = [
            { id: "lnk_yt1", kind: "link", title: "YouTube", url: "https://youtube.com/@varsha", active: true, clicks: 0, views: 0 },
            { id: "lnk_fb1", kind: "link", title: "Facebook", url: "https://facebook.com/varsha", active: true, clicks: 0, views: 0 },
            { id: "lnk_lk1", kind: "link", title: "Locked VIP", url: "https://example.com/vip", locked: true, lockType: "password", lockPass: "1234", active: true, clicks: 0, views: 0 }
          ];
          Store.commit();
          location.hash = "#/u/varshatest";
        }""")
        await page.wait_for_timeout(1000)

        # Verify mobile bio-link dots presence and bounding box / style
        info = await page.evaluate("""() => {
          const links = Array.from(document.querySelectorAll(".bio-page__mobile-view .bio-link"));
          return links.map(el => {
            const dots = el.querySelector(".bio-link__dots");
            const txt = el.querySelector(".tile__title");
            const elRect = el.getBoundingClientRect();
            const dRect = dots ? dots.getBoundingClientRect() : null;
            const tRect = txt ? txt.getBoundingClientRect() : null;
            const cs = dots ? getComputedStyle(dots) : null;
            return {
              title: txt ? txt.textContent.trim() : "",
              locked: el.classList.contains("bio-link--locked"),
              hasDots: !!dots,
              dotsText: dots ? dots.textContent.trim() : "",
              dotsWidth: dRect ? Math.round(dRect.width) : 0,
              dotsHeight: dRect ? Math.round(dRect.height) : 0,
              dotsBg: cs ? cs.backgroundColor : "",
              dotsRightInset: dRect ? Math.round(elRect.right - dRect.right) : null,
              overlapsText: (dRect && tRect) ? (tRect.right > dRect.left + 1) : false
            };
          });
        }""")
        print("BIO_LINKS_INFO:", json.dumps(info))
        assert len(info) == 3, f"Expected 3 links, got {len(info)}"
        assert info[0]["hasDots"] and info[0]["dotsWidth"] > 0 and info[0]["dotsHeight"] > 0, "First link missing visible dots"
        assert info[1]["hasDots"] and info[1]["dotsWidth"] > 0, "Second link missing visible dots"
        assert not info[2]["hasDots"], "Locked link should not expose dots button"
        assert not info[0]["overlapsText"] and not info[1]["overlapsText"], "Dots overlap title text"
        assert info[0]["dotsBg"] in ("rgba(0, 0, 0, 0)", "transparent"), f"Unexpected dots bg: {info[0]['dotsBg']}"

        # Track popup windows or navigation when clicking dots
        popups = []
        page.on("popup", lambda p2: popups.append(p2.url))
        start_url = page.url

        await page.click('.bio-page__mobile-view .bio-link:first-child .bio-link__dots')
        await page.wait_for_timeout(300)

        pop_state = await page.evaluate("""() => {
          const pop = document.querySelector(".preview-menu-popover");
          const items = pop ? Array.from(pop.querySelectorAll(".preview-menu-item")).map(x => x.textContent.trim()) : [];
          const rect = pop ? pop.getBoundingClientRect() : null;
          return {
            open: !!pop,
            items,
            withinViewport: rect ? (rect.left >= 0 && rect.right <= window.innerWidth && rect.top >= 0 && rect.bottom <= window.innerHeight) : false
          };
        }""")
        print("POPOVER_OPEN:", json.dumps(pop_state))
        assert pop_state["open"] and pop_state["items"] == ["Share link", "Copy link", "Open link"], f"Unexpected popover: {pop_state}"
        assert pop_state["withinViewport"], "Popover clipped outside viewport"
        assert len(popups) == 0, f"Unexpected new tab opened: {popups}"
        assert page.url == start_url, "Unexpected page navigation"

        # Verify clicking outside closes popover
        await page.click(".bio-page__name")
        await page.wait_for_timeout(200)
        still_open = await page.evaluate("!!document.querySelector('.preview-menu-popover')")
        assert not still_open, "Popover did not close on outside click"

        # Also test Bento layout dots on mobile (#/u/sample-kurzgesagt)
        await page.goto("http://localhost:8080/#/u/sample-kurzgesagt", wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)
        bento_dots = await page.evaluate("""() => {
          const dots = Array.from(document.querySelectorAll(".bio-page__mobile-view .bio-link__dots"));
          return { count: dots.length, visible: dots.filter(d => d.getBoundingClientRect().width > 0).length };
        }""")
        print("BENTO_MOBILE_DOTS:", json.dumps(bento_dots))
        assert bento_dots["count"] > 0 and bento_dots["visible"] == bento_dots["count"], f"Bento mobile dots mismatch: {bento_dots}"

        await browser.close()
        print("LIVE_BIO_DOTS_OK")

asyncio.run(main())
