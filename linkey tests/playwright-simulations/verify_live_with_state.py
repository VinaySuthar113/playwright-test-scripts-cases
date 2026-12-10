import json
import asyncio
from playwright.async_api import async_playwright

async def verify_live_with_state():
    async with async_playwright() as p:
        b = await p.chromium.launch(channel="msedge", headless=True)
        ctx = await b.new_context(
            viewport={"width": 375, "height": 812},
            has_touch=True,
            is_mobile=True,
            user_agent="Mozilla/5.0 (iPhone; CPU iPhone OS 16_6 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.6 Mobile/15E148 Safari/604.1"
        )
        page = await ctx.new_page()

        # First navigate to origin to allow setting localStorage
        await page.goto("https://vinaysuthar113.github.io/linkey/", wait_until="networkidle")

        # Set localStorage with state including auth signedIn AND seedVersion: 3
        await page.evaluate("""() => {
            const state = {
                seedVersion: 3,
                user: {
                    id: "u_demo",
                    name: "Vinay Suthar",
                    email: "vinay@example.com",
                    handle: "vinaysuthar"
                },
                profile: {
                    title: "Vinay Suthar",
                    bio: "Hello everyone, I am a newbie.",
                    theme: "bubblegum"
                },
                auth: {
                    signedIn: true,
                    provider: "local",
                    onboarded: true,
                    userId: "u_demo",
                    email: "vinay@example.com"
                },
                links: [
                    { id: "l1", title: "Instagram", url: "https://instagram.com/vinay", active: true },
                    { id: "l2", title: "WhatsApp", url: "https://wa.me/919928063740", active: true },
                    { id: "l3", title: "Portfolio", url: "https://designer-vinay-suthar.vercel.app", active: true },
                    { id: "l4", title: "YouTube", url: "https://youtube.com", active: true },
                    { id: "l5", title: "Twitter", url: "https://twitter.com", active: true },
                    { id: "l6", title: "LinkedIn", url: "https://linkedin.com", active: true },
                    { id: "l7", title: "GitHub", url: "https://github.com", active: true }
                ],
                settings: {},
                ui: {}
            };
            localStorage.setItem("linkey.state.v1", JSON.stringify(state));
        }""")

        # Navigate to #/links
        await page.goto("https://vinaysuthar113.github.io/linkey/#/links", wait_until="networkidle")
        await page.wait_for_timeout(1000)

        # Check scroll metrics on live site
        metrics = await page.evaluate("""() => {
            return {
                currentUrl: window.location.href,
                body_overflowY: window.getComputedStyle(document.body).overflowY,
                doc_scrollHeight: document.documentElement.scrollHeight,
                window_innerHeight: window.innerHeight,
                initial_scrollY: window.scrollY
            };
        }""")
        print("Live site metrics:", metrics)

        # Scroll down with mouse wheel
        await page.mouse.wheel(0, 450)
        await page.wait_for_timeout(400)
        scrollY_wheel = await page.evaluate("window.scrollY")
        print("Live site scrollY after wheel (450):", scrollY_wheel)

        # Programmatic scroll
        await page.evaluate("window.scrollTo(0, 350)")
        scrollY_prog = await page.evaluate("window.scrollY")
        print("Live site scrollY after scrollTo(0, 350):", scrollY_prog)

        # Take screenshot of live scrolled page
        await page.screenshot(path=r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\live_githubio_scrolled.png")
        print("Screenshot of live deployed site saved to live_githubio_scrolled.png")

        await b.close()

asyncio.run(verify_live_with_state())
