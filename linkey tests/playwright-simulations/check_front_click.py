from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
    page.evaluate('Store.signOut(); window.location.hash = "#/login";')
    page.wait_for_timeout(1000)
    
    info = page.evaluate('''() => {
        const frame = document.querySelector('.frame');
        const main = document.querySelector('.sphere-main');
        const items = Array.from(document.querySelectorAll('.item')).map((el, i) => {
            const r = el.getBoundingClientRect();
            return { i, x: el.dataset.offsetX, y: el.dataset.offsetY, r };
        });
        return {
            frameRect: frame ? frame.getBoundingClientRect() : null,
            mainRect: main ? main.getBoundingClientRect() : null,
            frontItems: items.filter(it => Math.abs(Number(it.x)) <= 3 && Math.abs(Number(it.y)) <= 2)
        };
    }''')
    print('Frame Rect:', info['frameRect'])
    print('Main Rect:', info['mainRect'])
    print('Front Items:', len(info['frontItems']), info['frontItems'][:3])
    
    # Click one of the front-facing items
    res = page.evaluate('''() => {
        const frontItem = document.querySelector('.item[data-offset-x="1"][data-offset-y="0"] .item__image') || document.querySelector('.item__image');
        if (frontItem) {
            frontItem.click();
            return 'clicked frontItem';
        }
        return 'not found';
    }''')
    print('Click result:', res)
    page.wait_for_timeout(800)
    
    enlarge = page.evaluate('''() => {
        const el = document.querySelector('.enlarge');
        return el ? { rect: el.getBoundingClientRect(), opacity: window.getComputedStyle(el).opacity, src: el.querySelector('img')?.src } : null;
    }''')
    print('Enlarge overlay:', enlarge)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\test_front_click.png')
    browser.close()
