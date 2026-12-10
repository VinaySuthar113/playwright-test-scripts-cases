import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1280, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # Set S.state.ui.previewDevice = 'desktop'
        await page.evaluate("""() => {
            const S = window.Store;
            if (S && S.state) {
                if (!S.state.ui) S.state.ui = {};
                S.state.ui.previewDevice = 'desktop';
                // 5 links with YouTube watch thumbnail
                S.state.links = [
                    { id: 'l1', title: 'WhatsApp', url: 'https://wa.me/919920063740', platform: 'whatsapp', active: true, priority: 'normal', clicks: 12 },
                    { id: 'l2', title: 'Portfolio', url: 'https://designer-vinay-suthar.vercel.app', platform: 'custom', active: true, priority: 'normal', clicks: 8 },
                    { id: 'l3', title: 'Instagram', url: 'https://instagram.com/vinaysuthar', platform: 'instagram', active: true, priority: 'normal', clicks: 5 },
                    { id: 'l4', title: 'Instagram', url: 'https://instagram.com', platform: 'instagram', active: true, priority: 'normal', clicks: 2 },
                    { id: 'l5', title: 'YouTube', url: 'https://youtube.com', platform: 'youtube', thumbnail: 'https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=500', active: true, priority: 'spotlight', clicks: 20 }
                ];
                if (window.App && window.App.navigate) {
                    window.App.navigate('links');
                }
            }
        }""")
        await page.wait_for_timeout(1500)

        await page.screenshot(path="C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/viewer5_bento_desktop_mode.png")
        print("Captured desktop mode screenshot with 5 links!")

        await browser.close()

asyncio.run(run())
