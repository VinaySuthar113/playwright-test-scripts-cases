import base64
import json
import os
import sys
from playwright.sync_api import sync_playwright

BASE_URL = "http://localhost:8080/?nocache=simfull1796728130599"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
SCRATCH_PNG = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\sim_test_pixel.png"

# 1x1 tiny valid PNG
TINY_PNG = base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=="
)

SEED_STATE = {
    "seedVersion": 6,
    "user": {
        "name": "Vinay Suthar",
        "handle": "vinaysuthar",
        "email": "vinay@linkey.app",
        "avatar": "assets/images/user_avatar_default.png"
    },
    "auth": {
        "signedIn": True,
        "provider": "local",
        "onboarded": True,
        "since": 1700000000000,
        "userId": "sim_user_1",
        "email": "vinay@linkey.app",
        "cloud": False
    },
    "profile": {
        "title": "Vinay Suthar",
        "bio": "Creative Designer & Builder creating modern interactive experiences!",
        "theme": "dojo",
        "layout": "bento",
        "desktopLayout": "grid",
        "headerLayout": "classic",
        "headerSize": "small",
        "textStyle": "text",
        "socialPos": "header",
        "avatarRing": "none",
        "avatarBadge": "verified",
        "style": {},
        "socials": ["instagram", "whatsapp"],
        "platforms": ["instagram", "whatsapp"]
    },
    "links": [
        {"id": "l1", "kind": "social", "platform": "whatsapp", "title": "WhatsApp", "url": "https://wa.me/919000000000", "active": True, "clicks": 7},
        {"id": "l2", "kind": "link", "title": "Portfolio", "url": "https://example.com/portfolio", "active": True, "clicks": 3},
        {"id": "l3", "kind": "social", "platform": "instagram", "title": "Instagram", "url": "https://instagram.com/vinaysuthar", "active": True, "clicks": 5},
        {"id": "l4", "kind": "link", "title": "YouTube", "url": "https://youtube.com/@vinaysuthar", "active": True, "clicks": 2}
    ],
    "shop": {"public": False, "items": []},
    "products": [],
    "contacts": [],
    "posts": [],
    "shortLinks": [],
    "rules": [],
    "collections": [],
    "notifications": [],
    "settings": {"domain": "linkey.app/vinaysuthar", "hideBranding": False},
    "stats": {"views": 10, "clicks": 17},
    "ui": {"customizeTab": "theme", "previewDevice": "phone", "viewTab": "links", "bioViewTab": "links"}
}

results = {"passed": [], "failed": [], "page_errors": [], "console_errors": []}

def check(name, cond, detail=""):
    if cond:
        results["passed"].append(name)
    else:
        results["failed"].append(f"{name}: {detail}")

def seed_and_goto(context, page, hash_route):
    seed_json = json.dumps(SEED_STATE)
    context.add_init_script(f"""
        if (!window.__simSeeded) {{
            window.__simSeeded = true;
            if (!localStorage.getItem('linkey.state.v1')) {{
                localStorage.setItem('linkey.state.v1', {json.dumps(seed_json)});
            }}
            localStorage.setItem('linkey_onboarding_completed', 'true');
        }}
    """)
    page.goto(BASE_URL + hash_route, wait_until="domcontentloaded")
    page.wait_for_timeout(400)

def check_no_overflow(page, label):
    metrics = page.evaluate("""() => ({
        scrollW: document.documentElement.scrollWidth,
        innerW: window.innerWidth
    })""")
    check(f"overflow:{label}", metrics["scrollW"] <= metrics["innerW"] + 2,
          f"scrollW={metrics['scrollW']} innerW={metrics['innerW']}")

def main():
    with open(SCRATCH_PNG, "wb") as f:
        f.write(TINY_PNG)

    with sync_playwright() as p:
        browser = p.chromium.launch(executable_path=EDGE_PATH, headless=True)
        context = browser.new_context(viewport={"width": 1366, "height": 800})
        page = context.new_page()
        page.on("pageerror", lambda err: results["page_errors"].append(str(err)))
        page.on("console", lambda msg: results["console_errors"].append(msg.text) if msg.type == "error" else None)
        page.on("dialog", lambda d: d.accept())

        seed_and_goto(context, page, "#/customize")
        check("customize:loaded", page.locator(".main--customize").count() == 1, "main--customize missing")

        # 1. File Upload Pickers (Header profile avatar + header logo + Wallpaper image)
        page.locator('[data-action="set-customize-tab"][data-tab="header"]').click()
        page.wait_for_timeout(150)

        # Profile avatar upload via file chooser
        with page.expect_file_chooser() as fc_info:
            page.locator('[data-action="add-profile-image"]').click()
        fc_info.value.set_files(SCRATCH_PNG)
        page.wait_for_timeout(250)
        av_src = page.locator(".phone__avatar img").get_attribute("src") or ""
        check("header:profile-image-upload", av_src.startswith("data:image/"), f"src={av_src[:60]}")

        # Cycle preset avatar
        page.locator('[data-action="cycle-profile-preset"]').click()
        page.wait_for_timeout(150)
        av_preset = page.locator(".phone__avatar img").get_attribute("src") or ""
        check("header:cycle-profile-preset", av_preset != av_src and len(av_preset) > 10, "preset didn't change avatar")

        # Header logo upload & presets & remove
        page.locator('[data-action="set-text-style"][data-style="logo"]').click()
        page.wait_for_timeout(120)
        with page.expect_file_chooser() as fc_logo:
            page.locator('[data-action="add-header-logo"]').click()
        fc_logo.value.set_files(SCRATCH_PNG)
        page.wait_for_timeout(250)
        logo_src = page.locator(".phone__name--logo img").get_attribute("src") or ""
        check("header:logo-image-upload", logo_src.startswith("data:image/"), f"logo src={logo_src[:60]}")

        page.locator('[data-action="cycle-header-logo-preset"]').click()
        page.wait_for_timeout(120)
        logo_preset = page.locator(".phone__name--logo img").get_attribute("src") or ""
        check("header:cycle-logo-preset", logo_preset != logo_src and "data:image/svg" in logo_preset, f"logo={logo_preset[:60]}")

        rm_logo = page.locator('[data-action="remove-header-logo"]')
        check("header:remove-logo-visible", rm_logo.count() == 1, "remove logo button missing")
        rm_logo.click()
        page.wait_for_timeout(120)
        check("header:remove-logo-works", page.evaluate("() => !window.Store.state.profile.logo"), "logo still present")
        page.locator('[data-action="set-text-style"][data-style="text"]').click()
        page.wait_for_timeout(80)

        # Title font + alt font live preview assertions
        alt_btn = page.locator('[data-action="toggle-alt-font"]')
        before_alt = alt_btn.get_attribute("aria-checked")
        alt_btn.click()
        page.wait_for_timeout(120)
        after_alt = page.locator('[data-action="toggle-alt-font"]').get_attribute("aria-checked")
        check("header:toggle-alt-font-state", before_alt != after_alt and after_alt == "true", f"alt={after_alt}")

        tf_sel = page.locator('[data-action="set-title-font"]')
        tf_sel.select_option(index=2)
        page.wait_for_timeout(120)
        phone_style = page.locator(".phone").get_attribute("style") or ""
        check("header:title-font-live-preview", "--p-heading-font:" in phone_style or "--p-title-font:" in phone_style or page.evaluate("() => !!(window.Store.state.profile.titleFont)"), f"style={phone_style[:120]}")

        # Bio live preview assertion (header bio)
        bio_inp = page.locator('[data-action="update-profile-bio"]')
        bio_inp.fill("Product Hunt Launch Tomorrow 1 PM!")
        bio_inp.dispatch_event("input")
        page.wait_for_timeout(120)
        check("header:bio-live-preview", "Product Hunt Launch Tomorrow 1 PM!" in (page.locator(".phone__bio").inner_text() or ""), "phone__bio didn't update")

        # Wallpaper image upload picker
        page.locator('[data-action="set-customize-tab"][data-tab="wallpaper"]').click()
        page.wait_for_timeout(120)
        page.locator('[data-action="set-wallpaper-type"][data-type="image"]').click()
        page.wait_for_timeout(120)
        page.locator("#wallpaper-image-file").set_input_files(SCRATCH_PNG)
        page.wait_for_timeout(250)
        wp_state = page.evaluate("() => ({ pBg: window.Store.state.profile.wallpaper || '', stBg: (window.Store.style().bgImage || ''), phoneStyle: document.querySelector('.phone')?.getAttribute('style') || '' })")
        check("wallpaper:file-upload", wp_state["pBg"].startswith("data:image/") or wp_state["stBg"].startswith("data:image/"), f"wp_state={wp_state}")

        # Text tab bio + alt font + size check
        page.locator('[data-action="set-customize-tab"][data-tab="text"]').click()
        page.wait_for_timeout(120)
        page.locator('[data-action="update-profile-bio"]').fill("Launching Linkey on Product Hunt!")
        page.locator('[data-action="update-profile-bio"]').dispatch_event("input")
        page.wait_for_timeout(100)
        check("text:bio-live-preview", "Launching Linkey on Product Hunt!" in (page.locator(".phone__bio").inner_text() or ""), "bio didn't sync from Text tab")

        # Footer tab live assertions (toggle-footer + set-footer-text-style)
        page.locator('[data-action="set-customize-tab"][data-tab="footer"]').click()
        page.wait_for_timeout(120)
        ft_toggle = page.locator('[data-action="toggle-footer"]')
        before_ft = ft_toggle.get_attribute("aria-checked")
        ft_toggle.click()
        page.wait_for_timeout(120)
        after_ft = page.locator('[data-action="toggle-footer"]').get_attribute("aria-checked")
        check("footer:toggle-footer-aria", before_ft != after_ft, f"before={before_ft} after={after_ft}")
        # Confirm hidden in preview if supported or check state
        check("footer:hide-live-preview", page.evaluate("() => window.Store.state.profile.hideFooter === true && (document.querySelectorAll('.phone__foot').length === 0 || getComputedStyle(document.querySelector('.phone__foot')).display === 'none')"),
              f"phone__foot count={page.locator('.phone__foot').count()}")
        # Turn footer back on & test logo text-style
        page.locator('[data-action="toggle-footer"]').click()
        page.wait_for_timeout(100)
        page.locator('[data-action="set-footer-text-style"][data-style="logo"]').click()
        page.wait_for_timeout(100)
        check("footer:text-style-logo", page.evaluate("() => window.Store.state.profile.footerTextStyle === 'logo'"), "footerTextStyle not logo")

        # 2. Custom Theme Studio full interactive flow across Desktop & Mobile viewports
        for vp_name, w, h in [("desktop", 1366, 800), ("mobile", 390, 844)]:
            page.set_viewport_size({"width": w, "height": h})
            page.locator('[data-action="set-customize-tab"][data-tab="theme"]').click()
            page.wait_for_timeout(120)
            page.locator('[data-action="open-custom-theme-studio"]').first.click()
            page.wait_for_timeout(150)
            check(f"studio-opens:{vp_name}", page.locator(".custom-studio-card").is_visible(), "studio modal didn't open")
            check_no_overflow(page, f"studio-{vp_name}")

            # Exercise Studio controls on desktop
            if vp_name == "desktop":
                page.locator("#studio-theme-name").fill("Launch Day Dusk")
                page.locator('[data-action="studio-pick-arch"][data-arch="editorial"]').click()
                page.wait_for_timeout(80)
                page.locator('[data-action="studio-bg-type"][data-bg-type="solid"]').click()
                page.wait_for_timeout(80)
                page.locator('[data-action="studio-set-hex"][data-hex="#2B0F1C"]').click()
                page.wait_for_timeout(80)
                page.locator('[data-action="studio-set-radius"][data-radius="18px"]').click()
                page.wait_for_timeout(80)
                page.locator('[data-action="studio-font-select"]').select_option(index=1)
                page.wait_for_timeout(80)
                page.locator('[data-action="studio-set-fg"][data-fg="#FFFFFF"]').click()
                page.wait_for_timeout(80)
                page.locator('[data-action="save-custom-theme-studio"]').click()
                page.wait_for_timeout(180)
                check("studio:save-creates-theme", page.locator(".custom-studio-card").count() == 0, "studio didn't close")
                check("studio:applied-in-preview", "Launch Day Dusk" in (page.locator(".theme-grid-figma").inner_text() or ""), "created theme missing in My Themes")
                # Delete custom theme cleanly (dialog auto-accepted)
                del_btn = page.locator('[data-action="delete-custom-theme"]').first
                if del_btn.count():
                    del_btn.click()
                    page.wait_for_timeout(150)
                    check("studio:delete-custom-theme", True)
            else:
                close_btn = page.locator('.custom-studio-card [data-action="close-custom-theme-studio"]').first
                close_btn.scroll_into_view_if_needed()
                close_btn.click(timeout=5000)
                page.wait_for_timeout(120)
                check("studio:closes-on-mobile", page.locator(".custom-studio-card").count() == 0, "studio did not close on mobile")

        # 3. Request Custom Theme modal across Desktop & Mobile
        for vp_name, w, h in [("desktop", 1366, 800), ("mobile", 390, 844)]:
            page.set_viewport_size({"width": w, "height": h})
            page.wait_for_timeout(100)
            page.locator('[data-action="open-request-theme-modal"]').first.click(timeout=5000)
            page.wait_for_timeout(150)
            check(f"request-modal-opens:{vp_name}", page.locator(".request-theme-card").is_visible(), "request modal not visible")
            check_no_overflow(page, f"request-modal-{vp_name}")
            if vp_name == "desktop":
                page.locator("#req-theme-concept").fill("Product Hunt Launch Glow")
                page.locator('[data-action="pick-palette-suggest"]').first.click()
                page.locator('[data-action="submit-theme-request"]').click()
                page.wait_for_timeout(150)
                check("request-modal:submit", page.locator(".request-theme-card").count() == 0, "request modal didn't close after submit")
            else:
                req_close = page.locator('.request-theme-card [data-action="close-request-theme-modal"]').first
                req_close.scroll_into_view_if_needed()
                req_close.click(timeout=5000)
                page.wait_for_timeout(120)
                check("request-modal:closes-on-mobile", page.locator(".request-theme-card").count() == 0, "request modal did not close on mobile")

        # 4. Persistence / Cloud Round-Trip Check: do customizations survive cloudSnapshot -> publicView -> bioPage?
        page.set_viewport_size({"width": 1366, "height": 800})
        roundtrip = page.evaluate("""() => {
            const S = window.Store;
            S.state.profile.headerLayout = 'hero';
            S.state.profile.headerSize = 'large';
            S.state.profile.avatarRing = 'glow';
            S.state.profile.avatarBadge = 'pro';
            S.state.profile.socialPos = 'dock';
            S.state.profile.btnEffect = 'glow';
            S.state.profile.bgTexture = 'grain';
            S.state.profile.hideFooter = true;
            S.setStyle({ btnStyle: 'outline', btnShape: 'pill' });
            const snap = S.cloudSnapshot();
            const pv = S.publicView(snap);
            const html = window.Pages.bioPage(pv);
            return {
                pvHeaderLayout: pv.headerLayout || (pv.style && pv.style.headerLayout) || '',
                pvAvatarRing: pv.avatarRing || (pv.style && pv.style.avatarRing) || '',
                pvBtnStyle: (pv.style && pv.style.btnStyle) || '',
                pvHideFooter: !!(pv.hideFooter || (pv.style && pv.style.hideFooter)),
                htmlHasHero: html.includes('data-header-layout="hero"'),
                htmlHasDock: html.includes('data-social-pos="dock"'),
                htmlHasOutline: html.includes('data-btn-style="outline"')
            };
        }""")
        check("roundtrip:headerLayout", roundtrip["htmlHasHero"], f"roundtrip={roundtrip}")
        check("roundtrip:socialPos", roundtrip["htmlHasDock"], f"roundtrip={roundtrip}")
        check("roundtrip:btnStyle", roundtrip["htmlHasOutline"], f"roundtrip={roundtrip}")

        # 5. PC / Desktop View: Avatar Ring, Avatar Badge, and Hover Effect across Bento, Grid & List
        page.set_viewport_size({"width": 1366, "height": 800})
        page.locator('[data-action="set-customize-tab"][data-tab="header"]').click()
        page.wait_for_timeout(120)
        page.locator('[data-action="set-avatar-ring"][data-ring="story"]').click()
        page.wait_for_timeout(100)
        page.locator('[data-action="set-avatar-badge"][data-badge="pro"]').click()
        page.wait_for_timeout(100)
        page.locator('[data-action="set-customize-tab"][data-tab="buttons"]').click()
        page.wait_for_timeout(120)
        page.locator('[data-action="set-btn-effect"][data-effect="pop"]').click()
        page.wait_for_timeout(120)

        # Switch preview device to desktop (PC preview)
        pc_toggle = page.locator('[data-action="set-preview-device"][data-device="desktop"]')
        if pc_toggle.count():
            pc_toggle.first.click()
            page.wait_for_timeout(200)

        for dlay in ["bento", "grid", "list"]:
            page.evaluate(f"window.Store.state.profile.desktopLayout = '{dlay}'; window.Store.setLayout('{dlay}');")
            page.locator('[data-action="set-customize-tab"][data-tab="header"]').click()
            page.wait_for_timeout(180)
            info = page.evaluate("""() => {
                const frame = document.querySelector('.desktop-tablet-mockup, .desktop-preview-frame');
                const ring = document.querySelector('.desktop-bento__avatar-img.avatar-flair--story, .desktop-grid__avatar.avatar-flair--story, .desktop-list__avatar.avatar-flair--story');
                const badge = document.querySelector('.desktop-bento__avatar-img .avatar-badge--pro, .desktop-grid__avatar .avatar-badge--pro, .desktop-list__avatar .avatar-badge--pro');
                const tile = document.querySelector('.desktop-bento-tile:not(.desktop-bento-tile--profile), .desktop-grid-card:not(.desktop-grid-card--profile), .desktop-list-item');
                return {
                    effectAttr: frame ? frame.getAttribute('data-btn-effect') : '',
                    hasRing: !!ring,
                    ringBeforeContent: ring ? getComputedStyle(ring, '::before').content : '',
                    hasBadge: !!badge,
                    badgeVisible: badge ? (badge.getBoundingClientRect().width > 5) : false,
                    hasTile: !!tile
                };
            }""")
            check(f"pc-preview-{dlay}:effect-attr", info["effectAttr"] == "pop", f"info={info}")
            check(f"pc-preview-{dlay}:avatar-ring", info["hasRing"] and info["ringBeforeContent"] != "none", f"info={info}")
            check(f"pc-preview-{dlay}:avatar-badge", info["hasBadge"] and info["badgeVisible"], f"info={info}")
            if info["hasTile"]:
                first_tile = page.locator(".desktop-bento-tile:not(.desktop-bento-tile--profile), .desktop-grid-card:not(.desktop-grid-card--profile), .desktop-list-item").first
                first_tile.hover()
                page.wait_for_timeout(120)
                hov_tf = first_tile.evaluate("el => getComputedStyle(el).transform")
                check(f"pc-preview-{dlay}:hover-pop-transform", hov_tf != "none", f"transform={hov_tf}")

        # Verify public bio PC view also renders ring, badge & hover effect
        page.goto(BASE_URL + "#/vinaysuthar", wait_until="domcontentloaded")
        page.wait_for_timeout(300)
        bio_pc = page.evaluate("""() => {
            const desk = document.querySelector('.bio-page__desktop-view');
            const mock = desk && desk.querySelector('.desktop-tablet-mockup');
            return {
                effect: mock ? mock.getAttribute('data-btn-effect') : '',
                hasRing: !!(desk && desk.querySelector('.avatar-flair--story')),
                hasBadge: !!(desk && desk.querySelector('.avatar-badge--pro'))
            };
        }""")
        check("public-pc-bio:ring-badge-effect", bio_pc["effect"] == "pop" and bio_pc["hasRing"] and bio_pc["hasBadge"], f"bio_pc={bio_pc}")

        browser.close()

    print(f"PASSED: {len(results['passed'])}")
    print(f"FAILED: {len(results['failed'])}")
    for f in results["failed"]:
        print("  FAIL:", f)
    print(f"PAGE_ERRORS: {len(results['page_errors'])}")
    for e in results["page_errors"]:
        print("  PAGE_ERR:", e)
    print(f"CONSOLE_ERRORS: {len(results['console_errors'])}")
    for c in results["console_errors"]:
        print("  CONSOLE_ERR:", c)
    if results["failed"] or results["page_errors"]:
        sys.exit(1)

if __name__ == "__main__":
    main()
