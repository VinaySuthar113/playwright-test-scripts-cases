import shutil
import time
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)

    # 1. Desktop Mode Links view (with viewTab = 'links')
    page = browser.new_page(viewport={'width': 1366, 'height': 768})
    page.goto('http://localhost:8080/#/links')
    page.wait_for_timeout(2000)

    # Click desktop device toggle
    btns = page.query_selector_all('button')
    for b in btns:
        if b.get_attribute('data-device') == 'desktop':
            b.click()
            break
    page.wait_for_timeout(1000)

    page.screenshot(path='verified_links_desktop_links_tab.png')
    print('Captured: verified_links_desktop_links_tab.png')

    # 2. Click Shop tab in rail
    shop_tab_btn = page.query_selector('.rail-view-toggle button[data-tab="shop"]')
    if shop_tab_btn:
        shop_tab_btn.click()
        page.wait_for_timeout(1000)
        page.screenshot(path='verified_links_desktop_shop_tab.png')
        print('Captured: verified_links_desktop_shop_tab.png')

    # 3. Test Public Bio page with new bubblegum toggle styling
    page.goto('http://localhost:8080/#/u/vinaysuthar')
    page.wait_for_timeout(2000)
    page.screenshot(path='verified_public_bio_desktop.png')
    print('Captured: verified_public_bio_desktop.png')

    # Click Shop tab on public page
    bio_shop_tab = page.query_selector('.desktop-bento__view-tab[data-tab="shop"]')
    if bio_shop_tab:
        bio_shop_tab.click()
        page.wait_for_timeout(1000)
        page.screenshot(path='verified_public_bio_shop_view.png')
        print('Captured: verified_public_bio_shop_view.png')

    browser.close()

# Copy to artifacts directory
target_dir = r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121'
for name in [
    'verified_links_desktop_links_tab.png',
    'verified_links_desktop_shop_tab.png',
    'verified_public_bio_desktop.png',
    'verified_public_bio_shop_view.png'
]:
    try:
        shutil.copyfile(name, f'{target_dir}\\{name}')
        print(f'Copied {name} to artifacts')
    except Exception as e:
        print(f'Error copying {name}:', e)
