import asyncio
from playwright.async_api import async_playwright

async def run():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        page = await browser.new_page(viewport={"width": 1440, "height": 900})
        await page.goto("http://127.0.0.1:5200/#/links")
        await page.wait_for_timeout(2000)

        pinks = await page.evaluate('''() => {
            const allElements = Array.from(document.querySelectorAll('*'));
            const matches = [];
            for (const el of allElements) {
                const cs = window.getComputedStyle(el);
                const bg = cs.backgroundColor;
                const col = cs.color;
                const border = cs.borderColor;
                const fill = cs.fill;
                const stroke = cs.stroke;
                
                // Check for pinkish or purple colors (high red, low/medium green, high blue or specific pink tones)
                [bg, col, border, fill, stroke].forEach(c => {
                    if (c && c.startsWith('rgb')) {
                        const m = c.match(/\\d+/g);
                        if (m && m.length >= 3) {
                            const r = parseInt(m[0]), g = parseInt(m[1]), b = parseInt(m[2]);
                            if (r > 150 && b > 80 && g < 150) {
                                matches.push({ tag: el.tagName, cls: el.className, prop: c });
                            }
                        }
                    }
                });
            }
            return matches.slice(0, 30);
        }''')
        print("Pinks/purples found:", pinks)
        await browser.close()

if __name__ == "__main__":
    asyncio.run(run())
