import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        context = await browser.new_context(viewport={'width': 1366, 'height': 850})
        page = await context.new_page()

        await page.goto("file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html", wait_until="domcontentloaded", timeout=10000)
        await page.wait_for_timeout(1000)

        # Inspect classes and styles of .desktop-tablet-grid
        info = await page.evaluate("""() => {
            const grid = document.querySelector('.desktop-tablet-grid');
            if (!grid) return 'No grid found';
            const comp = window.getComputedStyle(grid);
            const children = Array.from(grid.children).map(c => ({
                tag: c.tagName,
                className: c.className,
                gridColumn: window.getComputedStyle(c).gridColumn,
                gridRow: window.getComputedStyle(c).gridRow
            }));
            return {
                gridClass: grid.className,
                gridTemplateColumns: comp.gridTemplateColumns,
                gridTemplateRows: comp.gridTemplateRows,
                children: children
            };
        }""")
        print("DOM Info:", info)

        desktopBtn = await page.query_selector('button[data-device="desktop"]')
        if desktopBtn:
            await desktopBtn.click()
            await page.wait_for_timeout(1000)
            info2 = await page.evaluate("""() => {
                const grid = document.querySelector('.desktop-tablet-grid');
                if (!grid) return 'No grid found';
                const comp = window.getComputedStyle(grid);
                const children = Array.from(grid.children).map(c => ({
                    tag: c.tagName,
                    className: c.className,
                    gridColumn: window.getComputedStyle(c).gridColumn,
                    gridRow: window.getComputedStyle(c).gridRow
                }));
                return {
                    gridClass: grid.className,
                    gridTemplateColumns: comp.gridTemplateColumns,
                    gridTemplateRows: comp.gridTemplateRows,
                    children: children
                };
            }""")
            print("After Desktop Click DOM Info:", info2)

        await browser.close()

asyncio.run(run())
