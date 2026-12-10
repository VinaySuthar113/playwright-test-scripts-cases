import json
from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", headless=True)
    c = b.new_context(viewport={"width": 1366, "height": 800})
    pg = c.new_page()
    pg.add_init_script("localStorage.setItem('linkey_onboarding_completed', 'true');")
    pg.goto("http://localhost:8080/#/links", wait_until="domcontentloaded")
    pg.wait_for_timeout(400)
    pg.evaluate("""() => {
        const S = window.Store;
        S.setTheme('bubblegum');
        S.setStyle({ wallpaperType: 'fill', bgHex: '#49061d', font: 'audiowide', titleFont: 'Audiowide', btnShape: 'pill', btnRadius: 'pill', bgTexture: 'grid' });
        S.state.ui.previewDevice = 'phone';
        S.commit();
    }""")
    pg.reload(wait_until="domcontentloaded")
    pg.wait_for_timeout(400)

    preview = pg.evaluate("""() => {
        const n = document.querySelector('.phone__name');
        const bio = document.querySelector('.phone__bio');
        const l = document.querySelector('.phone__link');
        const soc = document.querySelector('.phone__socials svg');
        return {
            nameColor: getComputedStyle(n).color,
            nameFont: getComputedStyle(n).fontFamily,
            bioColor: getComputedStyle(bio).color,
            socColor: getComputedStyle(soc).color,
            linkRadius: getComputedStyle(l).borderRadius,
            linkFont: getComputedStyle(l).fontFamily
        };
    }""")
    print("PREVIEW (.phone):", preview)

    pg.set_viewport_size({"width": 390, "height": 844})
    pg.goto("http://localhost:8080/#/u/vinaysuthar", wait_until="domcontentloaded")
    pg.wait_for_timeout(400)
    live = pg.evaluate("""() => {
        const n = document.querySelector('.bio-page__name');
        const bio = document.querySelector('.bio-page__bio');
        const l = document.querySelector('.bio-link');
        const soc = document.querySelector('.bio-page__socials svg');
        return {
            nameColor: getComputedStyle(n).color,
            nameFont: getComputedStyle(n).fontFamily,
            bioColor: getComputedStyle(bio).color,
            socColor: getComputedStyle(soc).color,
            linkRadius: getComputedStyle(l).borderRadius,
            linkFont: getComputedStyle(l).fontFamily
        };
    }""")
    print("LIVE (.bio-page):", live)

    assert preview["nameColor"] == live["nameColor"] == "rgb(255, 255, 255)", f"Name color mismatch: {preview} vs {live}"
    assert preview["bioColor"] == live["bioColor"] == "rgb(255, 255, 255)", f"Bio color mismatch: {preview} vs {live}"
    assert preview["socColor"] == live["socColor"] == "rgb(255, 255, 255)", f"Social color mismatch: {preview} vs {live}"
    assert preview["nameFont"] == live["nameFont"], f"Name font mismatch: {preview} vs {live}"
    assert preview["linkFont"] == live["linkFont"], f"Link font mismatch: {preview} vs {live}"
    assert preview["linkRadius"] == live["linkRadius"] == "999px", f"Link radius mismatch: {preview} vs {live}"
    b.close()
print("MOBILE_PARITY_OK")
