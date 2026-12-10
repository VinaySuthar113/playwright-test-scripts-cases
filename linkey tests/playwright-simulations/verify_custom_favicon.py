import asyncio
import json
from playwright.async_api import async_playwright

EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch(executable_path=EDGE, headless=True)
        ctx = await browser.new_context(viewport={"width": 1280, "height": 860})
        page = await ctx.new_page()

        await page.goto("http://localhost:8080/#/links", wait_until="domcontentloaded")
        await page.wait_for_timeout(1200)
        await page.evaluate("""() => {
          localStorage.setItem("linkey_tour_seen", "1");
          document.getElementById("linkey-tour-overlay")?.remove();
          Store.signUp({ name: "Vinay Suthar", email: "vinay.fav@example.com", handle: "vinayfav" });
          Store.state.auth.onboarded = true;
          Store.updateProfile({ avatar: "assets/images/showcase/sample-billieeilish-avatar.webp" });
          Store.updateUser({ avatar: "assets/images/showcase/sample-billieeilish-avatar.webp" });
          Store.commit();
          location.hash = "#/settings";
        }""")
        await page.wait_for_timeout(1000)

        # Verify Settings UI controls exist
        ui_check = await page.evaluate("""() => ({
          input: !!document.getElementById("f-setting-favicon"),
          useAvatarBtn: !!document.querySelector('[data-action="use-avatar-favicon"]'),
          uploadInput: !!document.querySelector('[data-setting-favicon-upload]'),
          previewSrc: document.querySelector('[data-favicon-preview]')?.getAttribute("src") || ""
        })""")
        print("SETTINGS_FAVICON_UI:", json.dumps(ui_check))
        assert ui_check["input"] and ui_check["useAvatarBtn"] and ui_check["uploadInput"], f"Missing UI controls: {ui_check}"

        # Click "Use profile photo" shortcut
        await page.click('[data-action="use-avatar-favicon"]')
        await page.wait_for_timeout(400)
        saved_fav = await page.evaluate("Store.state.settings.favicon")
        assert saved_fav == "assets/images/showcase/sample-billieeilish-avatar.webp", f"Avatar shortcut failed: {saved_fav}"

        # Enter a custom HTTPS URL and save
        await page.fill("#f-setting-favicon", "https://example.com/custom-icon.png")
        await page.click('[data-action="save-settings"]')
        await page.wait_for_timeout(400)
        saved_custom = await page.evaluate("Store.state.settings.favicon")
        assert saved_custom == "https://example.com/custom-icon.png", f"Custom favicon save failed: {saved_custom}"

        # Visit public bio page #/u/vinayfav -> verify <link rel="icon"> updated dynamically
        await page.evaluate("location.hash = '#/u/vinayfav'")
        await page.wait_for_timeout(800)
        bio_icon = await page.evaluate("""() => {
          const el = document.querySelector('link[rel="icon"]');
          return { href: el?.getAttribute("href"), type: el?.getAttribute("type") };
        }""")
        print("PUBLIC_BIO_FAVICON:", json.dumps(bio_icon))
        assert bio_icon["href"] == "https://example.com/custom-icon.png" and bio_icon["type"] is None, f"Public bio favicon mismatch: {bio_icon}"

        # Navigate back to dashboard #/links -> verify default Linkey icon restored
        await page.evaluate("location.hash = '#/links'")
        await page.wait_for_timeout(800)
        dash_icon = await page.evaluate("""() => {
          const el = document.querySelector('link[rel="icon"]');
          return { href: el?.getAttribute("href"), type: el?.getAttribute("type") };
        }""")
        print("DASHBOARD_FAVICON:", json.dumps(dash_icon))
        assert dash_icon["href"] == "assets/brand/logo.svg" and dash_icon["type"] == "image/svg+xml", f"Dashboard restore failed: {dash_icon}"

        await browser.close()
        print("CUSTOM_FAVICON_E2E_OK")

asyncio.run(main())
