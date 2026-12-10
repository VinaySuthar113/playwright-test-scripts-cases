import os
import json
import asyncio
from playwright.async_api import async_playwright

ARTIFACT_DIR = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"

async def run_tests():
    async with async_playwright() as p:
        browser = await p.chromium.launch(channel="msedge", headless=True)
        results = {}

        # ----------------------------------------------------
        # TEST 1: Mobile Phone (375 x 812 - iPhone X / 13 / 14)
        # ----------------------------------------------------
        context_mobile = await browser.new_context(
            viewport={"width": 375, "height": 812},
            device_scale_factor=2,
            is_mobile=True,
            has_touch=True
        )
        page = await context_mobile.new_page()

        await page.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page.wait_for_timeout(1000)

        # 1. Check sidebar is hidden
        sidebar_visible = await page.evaluate("""() => {
            const el = document.querySelector('.sidebar');
            if (!el) return false;
            const style = window.getComputedStyle(el);
            return style.display !== 'none' && style.visibility !== 'hidden' && el.offsetWidth > 0;
        }""")

        # 2. Check mobile bottom nav is visible
        bottom_nav_visible = await page.evaluate("""() => {
            const el = document.querySelector('.mobile-bottom-nav');
            if (!el) return false;
            const style = window.getComputedStyle(el);
            return style.display !== 'none' && el.offsetHeight > 0;
        }""")

        # 3. Check mobile preview fab is visible
        preview_fab_visible = await page.evaluate("""() => {
            const el = document.querySelector('.mobile-preview-fab');
            if (!el) return false;
            const style = window.getComputedStyle(el);
            return style.display !== 'none' && el.offsetHeight > 0;
        }""")

        # 4. Check horizontal overflow (zero horizontal scroll)
        has_h_overflow = await page.evaluate("""() => {
            return document.documentElement.scrollWidth > window.innerWidth;
        }""")

        # 5. Check desktop preview rail is hidden
        preview_rail_hidden = await page.evaluate("""() => {
            const el = document.querySelector('.preview-rail');
            if (!el) return true;
            const style = window.getComputedStyle(el);
            return style.display === 'none' || el.offsetWidth === 0;
        }""")

        results["mobile_375"] = {
            "sidebar_hidden": not sidebar_visible,
            "bottom_nav_visible": bottom_nav_visible,
            "preview_fab_visible": preview_fab_visible,
            "no_horizontal_overflow": not has_h_overflow,
            "desktop_preview_rail_hidden": preview_rail_hidden
        }

        # Take screenshot of Links view on Mobile
        links_screen_path = os.path.join(ARTIFACT_DIR, "responsive_mobile_links.png")
        await page.screenshot(path=links_screen_path)
        print("Captured mobile links screenshot:", links_screen_path)

        # Tap Customize in bottom nav
        await page.click('.mobile-bottom-nav [data-route="customize"]')
        await page.wait_for_timeout(600)
        customize_screen_path = os.path.join(ARTIFACT_DIR, "responsive_mobile_customize.png")
        await page.screenshot(path=customize_screen_path)
        print("Captured mobile customize screenshot:", customize_screen_path)

        # Tap Shop in bottom nav
        await page.click('.mobile-bottom-nav [data-route="shop"]')
        await page.wait_for_timeout(600)
        shop_screen_path = os.path.join(ARTIFACT_DIR, "responsive_mobile_shop.png")
        await page.screenshot(path=shop_screen_path)
        print("Captured mobile shop screenshot:", shop_screen_path)

        # Tap Preview FAB to test Live Preview Modal
        await page.click('.mobile-preview-fab')
        await page.wait_for_timeout(600)
        modal_open = await page.evaluate("""() => {
            const el = document.querySelector('.modal');
            return !!el && window.getComputedStyle(el).display !== 'none';
        }""")
        results["mobile_preview_modal_opens"] = modal_open
        preview_modal_screen_path = os.path.join(ARTIFACT_DIR, "responsive_mobile_preview_modal.png")
        await page.screenshot(path=preview_modal_screen_path)
        print("Captured mobile preview modal screenshot:", preview_modal_screen_path)

        # Close preview modal
        await page.click('[data-action="close-modal"]')
        await page.wait_for_timeout(400)

        # Tap More in bottom nav
        await page.click('.mobile-bottom-nav [data-action="open-mobile-more"]')
        await page.wait_for_timeout(600)
        more_modal_screen_path = os.path.join(ARTIFACT_DIR, "responsive_mobile_more_drawer.png")
        await page.screenshot(path=more_modal_screen_path)
        print("Captured mobile more drawer screenshot:", more_modal_screen_path)

        # Close more modal
        await page.click('[data-action="close-modal"]')
        await page.wait_for_timeout(400)

        # ----------------------------------------------------
        # TEST 2: Tablet (768 x 1024 - iPad Portrait)
        # ----------------------------------------------------
        context_tablet = await browser.new_context(
            viewport={"width": 768, "height": 1024},
            device_scale_factor=2
        )
        page_tablet = await context_tablet.new_page()
        await page_tablet.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page_tablet.wait_for_timeout(800)

        tablet_h_overflow = await page_tablet.evaluate("""() => {
            return document.documentElement.scrollWidth > window.innerWidth;
        }""")
        tablet_sidebar_hidden = await page_tablet.evaluate("""() => {
            const el = document.querySelector('.sidebar');
            if (!el) return true;
            return window.getComputedStyle(el).display === 'none';
        }""")
        results["tablet_768"] = {
            "sidebar_hidden": tablet_sidebar_hidden,
            "no_horizontal_overflow": not tablet_h_overflow
        }
        tablet_screen_path = os.path.join(ARTIFACT_DIR, "responsive_tablet_links.png")
        await page_tablet.screenshot(path=tablet_screen_path)
        print("Captured tablet links screenshot:", tablet_screen_path)

        # ----------------------------------------------------
        # TEST 3: Desktop (1280 x 800 - Standard Desktop)
        # ----------------------------------------------------
        context_desktop = await browser.new_context(
            viewport={"width": 1280, "height": 800},
            device_scale_factor=1
        )
        page_desktop = await context_desktop.new_page()
        await page_desktop.goto("http://127.0.0.1:5200/#/links", wait_until="networkidle")
        await page_desktop.wait_for_timeout(800)

        desktop_sidebar_visible = await page_desktop.evaluate("""() => {
            const el = document.querySelector('.sidebar');
            if (!el) return false;
            return window.getComputedStyle(el).display !== 'none' && el.offsetWidth > 150;
        }""")
        desktop_bottom_nav_hidden = await page_desktop.evaluate("""() => {
            const el = document.querySelector('.mobile-bottom-nav');
            if (!el) return true;
            return window.getComputedStyle(el).display === 'none';
        }""")
        desktop_preview_rail_visible = await page_desktop.evaluate("""() => {
            const el = document.querySelector('.preview-rail');
            if (!el) return false;
            return window.getComputedStyle(el).display !== 'none' && el.offsetWidth > 200;
        }""")
        desktop_text_customize_clipped = await page_desktop.evaluate("""() => {
            const el = document.querySelector('[data-route="customize"]');
            if (!el) return false;
            return el.innerText.includes('ustomize') && !el.innerText.includes('Customize');
        }""")

        results["desktop_1280"] = {
            "sidebar_visible": desktop_sidebar_visible,
            "bottom_nav_hidden": desktop_bottom_nav_hidden,
            "preview_rail_visible": desktop_preview_rail_visible,
            "text_not_clipped": not desktop_text_customize_clipped
        }
        desktop_screen_path = os.path.join(ARTIFACT_DIR, "responsive_desktop_links.png")
        await page_desktop.screenshot(path=desktop_screen_path)
        print("Captured desktop links screenshot:", desktop_screen_path)

        await browser.close()

        print("\n================== RESPONSIVE TEST AUDIT RESULTS ==================")
        print(json.dumps(results, indent=2))
        return results

if __name__ == "__main__":
    asyncio.run(run_tests())
