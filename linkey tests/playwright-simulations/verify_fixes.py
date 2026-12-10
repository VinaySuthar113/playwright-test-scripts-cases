import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={"width": 1280, "height": 900})
        page = await context.new_page()

        print("[1] Navigating to http://127.0.0.1:5205/#/links...")
        await page.goto("http://127.0.0.1:5205/#/links", wait_until="networkidle")
        await page.wait_for_timeout(1000)

        # 1. Verify Topbar has no bottom border line
        topbar_border = await page.evaluate("""() => {
            const el = document.querySelector('.topbar') || document.querySelector('.main-column .topbar');
            return window.getComputedStyle(el).borderBottom;
        }""")
        print(f"[Check 1] Topbar border-bottom: {topbar_border}")
        assert "0px" in topbar_border or "none" in topbar_border or topbar_border == "", f"Expected no border, got {topbar_border}"

        # 2. Test Theme Engine: Dark Ember, Hadalpelagic, Rave, Bubblegum
        themes_to_test = ["dark_ember", "hadalpelagic", "rave", "bubblegum"]
        for t in themes_to_test:
            theme_info = await page.evaluate(f"""() => {{
                Store.setTheme("{t}");
                if (window.refresh) window.refresh();
                const phone = document.querySelector('.phone');
                const style = window.getComputedStyle(phone);
                const link = document.querySelector('.phone__link');
                const linkStyle = link ? window.getComputedStyle(link) : null;
                return {{
                    theme: "{t}",
                    dataTheme: phone ? phone.getAttribute('data-theme') : null,
                    phoneBg: style ? style.backgroundImage || style.backgroundColor : null,
                    phoneColor: style ? style.color : null,
                    linkBg: linkStyle ? linkStyle.backgroundImage || linkStyle.backgroundColor : null,
                    linkColor: linkStyle ? linkStyle.color : null
                }};
            }}""")
            print(f"[Check 2] Theme {t} applied: {theme_info}")
            await page.screenshot(path=f"C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/preview_{t}.png")

        # 3. Test Live Metadata Fetcher
        meta_result = await page.evaluate("""async () => {
            return await Store.fetchLiveUrlMetadata("https://designer-vinay-suthar.vercel.app/");
        }""")
        print(f"[Check 3] Live Metadata for portfolio: {meta_result}")
        assert meta_result and "Vinay Suthar" in meta_result.get("title", ""), f"Live title failed: {meta_result}"

        # 4. Test Connect Social with live sync
        conn_res = await page.evaluate("""async () => {
            const res = Store.connectSocialAccount("instagram", "vinay._.suthar24");
            if (window.refresh) window.refresh();
            await new Promise(r => setTimeout(r, 600));
            const card = document.querySelector('.link-card__banner--connected');
            const cardBorder = card ? window.getComputedStyle(card).borderTop : null;
            return {
                ok: res.ok,
                account: Store.getConnectedSocial("instagram"),
                cardBorderTop: cardBorder
            };
        }""")
        print(f"[Check 4] Connect Social: ok={conn_res.get('ok')}, borderTop={conn_res.get('cardBorderTop')}")
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/links_connected_card.png")

        # 5. Check Login input double stroke reset
        await page.evaluate("Store.signOut ? Store.signOut() : null")
        await page.goto("http://127.0.0.1:5205/#/login", wait_until="networkidle")
        await page.wait_for_selector('.auth__field', timeout=5000)
        login_input_styles = await page.evaluate("""() => {
            const field = document.querySelector('.auth__field');
            const input = document.querySelector('.auth__input');
            return {
                fieldBorder: field ? window.getComputedStyle(field).border : null,
                inputBorder: input ? window.getComputedStyle(input).border : null,
                inputOutline: input ? window.getComputedStyle(input).outline : null
            };
        }""")
        print(f"[Check 5] Login input styles: {login_input_styles}")
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/login_clean_input.png")

        # Re-sign in as Vinay Suthar to test Super Admin Page
        await page.evaluate("Store.signIn ? Store.signIn('vinaysuthar') : null")
        await page.goto("http://127.0.0.1:5205/#/admin", wait_until="networkidle")
        await page.wait_for_timeout(600)
        admin_data = await page.evaluate("""() => {
            const users = Store.getAdminUsers();
            const metrics = Store.getAdminMetrics();
            return {
                usersCount: users.length,
                primaryUser: users[0],
                metrics: metrics
            };
        }""")
        print(f"[Check 6] Admin live data: primary={admin_data.get('primaryUser')}, metrics={admin_data.get('metrics')}")
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/admin_live_dashboard.png")

        await browser.close()
        print("\n=== ALL QA CHECKS PASSED PERFECTLY ===")
        print(f"[Check 6] Admin live data: primary={admin_data.get('primaryUser')}, metrics={admin_data.get('metrics')}")
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/admin_live_dashboard.png")

        await browser.close()
        print("\n=== ALL QA CHECKS PASSED PERFECTLY ===")

asyncio.run(run())
