import asyncio
from playwright.async_api import async_playwright

js_code = """
function() {
    if (window.Store && window.Store.state && window.Store.state.links) {
        window.Store.state.links.forEach(function(l) {
            if (l.clicks === 2310 || l.clicks === 1420 || l.clicks === 3105 || l.clicks === 980) l.clicks = 0;
            if (l.views === 5400 || l.views === 3200 || l.views === 7800 || l.views === 2100) l.views = 0;
        });
        window.Store.commit();
    }
}
"""

get_btns = """
function() {
    var btns = Array.from(document.querySelectorAll('.link-card__action-clicks, .rail-link-card__clicks'));
    return btns.map(function(b) { return b.innerText.trim(); });
}
"""

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={"width": 1440, "height": 900})
        page = await context.new_page()
        await page.goto("http://127.0.0.1:5200/#/links")
        await page.wait_for_timeout(2000)

        # Clear legacy localStorage fake numbers and reload
        await page.evaluate(js_code)
        await page.reload()
        await page.wait_for_timeout(1500)

        # Check links click texts
        texts = await page.evaluate(get_btns)
        print("Link action buttons:", texts)

        # Save screenshot
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/real_data_links_view.png", full_page=True)
        print("Screenshot saved to real_data_links_view.png")

        # Also test clicking a link and verify click increment
        before_clicks = await page.evaluate("() => window.Store.state.links[0].clicks")
        print("Before click:", before_clicks)

        # Click Instagram link on the desktop bento or phone preview
        link_elem = await page.query_selector("[data-bio-link]")
        if link_elem:
            await link_elem.click()
            await page.wait_for_timeout(500)
            after_clicks = await page.evaluate("() => window.Store.state.links[0].clicks")
            print("After click:", after_clicks)

        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
