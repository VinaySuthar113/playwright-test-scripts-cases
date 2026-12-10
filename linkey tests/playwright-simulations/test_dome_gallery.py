from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 1440, 'height': 900})
    
    errors = []
    page.on("pageerror", lambda err: errors.append(str(err)))
    page.on("console", lambda msg: print(f"Browser console [{msg.type}]: {msg.text}") if msg.type in ['error', 'warn'] else None)
    
    page.goto('http://127.0.0.1:5200/#/links', wait_until='networkidle')
    page.evaluate('Store.signOut(); window.location.hash = "#/login";')
    page.wait_for_timeout(1000)
    
    print('Checking Dome elements...')
    sphere_count = page.locator('.sphere-root').count()
    items_count = page.locator('.item').count()
    print(f'Found sphere-root: {sphere_count}, items: {items_count}')
    
    # Screenshot initial dome state
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_01_initial.png')
    
    # Drag gesture to rotate the dome
    main_el = page.locator('.sphere-main')
    box = main_el.bounding_box()
    if box:
        start_x = box['x'] + box['width'] * 0.7
        start_y = box['y'] + box['height'] * 0.5
        page.mouse.move(start_x, start_y)
        page.mouse.down()
        page.mouse.move(start_x - 180, start_y - 40, steps=10)
        page.mouse.up()
        page.wait_for_timeout(600)
        page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_02_dragged.png')
    
    # Click tile to enlarge
    tile = page.locator('.item__image').first
    tile.click()
    page.wait_for_timeout(700)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_03_enlarged.png')
    
    # Press Escape to close
    page.keyboard.press('Escape')
    page.wait_for_timeout(600)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_04_closed.png')
    
    # Check signup page too
    page.goto('http://127.0.0.1:5200/#/signup', wait_until='networkidle')
    page.wait_for_timeout(1000)
    page.screenshot(path=r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\dome_05_signup.png')
    
    browser.close()
    print('All Dome tests completed! Errors:', errors)
