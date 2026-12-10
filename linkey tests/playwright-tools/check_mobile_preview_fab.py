import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 390, 'height': 844}, is_mobile=True, has_touch=True)
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/links", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        fab = await page.query_selector(".mobile-preview-fab")
        if fab:
            await fab.click()
            await page.wait_for_timeout(1000)

        previewModalInfo = await page.evaluate("""() => {
            const modal = document.querySelector('.mobile-preview-modal, .preview-modal, .drawer');
            const phone = document.querySelector('.phone');
            return {
                modalFound: !!modal,
                modalClass: modal ? modal.className : 'none',
                modalDisplay: modal ? window.getComputedStyle(modal).display : 'none',
                phoneFound: !!phone,
                phoneDisplay: phone ? window.getComputedStyle(phone).display : 'none',
                phoneWidth: phone ? phone.getBoundingClientRect().width : 0
            };
        }""")
        print("Mobile Preview Modal Status:", previewModalInfo)
        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/mobile_preview_modal_state.png")
        await browser.close()

asyncio.run(run())
