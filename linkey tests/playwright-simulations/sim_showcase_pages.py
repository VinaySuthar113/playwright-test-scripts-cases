import sys
from playwright.sync_api import sync_playwright

BASE = "http://localhost:8080/"
EDGE_PATH = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
HANDLES = [
    ("sample-billieeilish", "Billie Eilish", "runner", "bento"),
    ("sample-kurzgesagt", "kurzgesagt", "hadalpelagic", "bento"),
    ("sample-jamieoliver", "Jamie Oliver", "bistro", "grid"),
    ("sample-redbull", "Red Bull", "dark_ember", "bento"),
    ("sample-katyperry", "Katy Perry", "bubblegum", "bento"),
    ("sample-drmarkhyman", "Dr. Mark Hyman", "art_gallery", "list"),
]

passed = []
failed = []
page_errors = []
console_errors = []

def check(name, cond, detail=""):
    if cond:
        passed.append(name)
    else:
        failed.append(f"{name}: {detail}")

with sync_playwright() as p:
    browser = p.chromium.launch(executable_path=EDGE_PATH, headless=True)
    ctx = browser.new_context(viewport={"width": 1366, "height": 800})
    page = ctx.new_page()
    page.on("pageerror", lambda err: page_errors.append(str(err)))
    page.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)

    # 1. Verify #/examples directory desktop & mobile
    for vp, w, h in [("desktop", 1366, 800), ("mobile", 390, 844)]:
        page.set_viewport_size({"width": w, "height": h})
        page.goto(BASE + "#/examples", wait_until="domcontentloaded")
        page.wait_for_timeout(900)
        count = page.locator(".showcase-card").count()
        over = page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2")
        check(f"examples:{vp}:cards", count == 6, f"count={count}")
        check(f"examples:{vp}:overflow", over, "horizontal overflow")

    # 2. Verify all 6 individual shareable URLs on desktop & mobile
    for handle, expected_name, theme, dlay in HANDLES:
        for vp, w, h in [("desktop", 1366, 800), ("mobile", 390, 844)]:
            page.set_viewport_size({"width": w, "height": h})
            page.goto(f"{BASE}#/u/{handle}", wait_until="domcontentloaded")
            page.wait_for_timeout(1200)
            info = page.evaluate("""() => {
                const bio = document.querySelector('.bio-page');
                const desk = document.querySelector('.bio-page__desktop-view');
                const mob = document.querySelector('.bio-page__mobile-view');
                const imgs = Array.from(document.querySelectorAll('.bio-page img')).filter(i => i.offsetParent !== null);
                const brokenImgs = imgs.filter(i => !i.complete || i.naturalWidth === 0).map(i => i.src);
                return {
                    hasBio: !!bio,
                    theme: bio ? bio.getAttribute('data-theme') : '',
                    dlay: bio ? bio.getAttribute('data-desktop-layout') : '',
                    text: bio ? bio.innerText.slice(0, 400) : '',
                    brokenImgs,
                    overflow: document.documentElement.scrollWidth <= window.innerWidth + 2
                };
            }""")
            check(f"{handle}:{vp}:loaded", info["hasBio"] and expected_name in info["text"], f"info={info}")
            check(f"{handle}:{vp}:theme-layout", info["theme"] == theme and info["dlay"] == dlay, f"got {info['theme']}/{info['dlay']}")
            check(f"{handle}:{vp}:overflow", info["overflow"], "horizontal overflow")
            if info["brokenImgs"]:
                print(f"WARN broken images on {handle} ({vp}): {info['brokenImgs']}")

    browser.close()

print(f"PASSED: {len(passed)}")
print(f"FAILED: {len(failed)}")
for f in failed:
    print("  FAIL:", f)
print(f"PAGE_ERRORS: {len(page_errors)}")
for e in page_errors:
    print("  PAGE_ERR:", e)
print(f"CONSOLE_ERRORS: {len(console_errors)}")
for c in console_errors:
    print("  CONSOLE_ERR:", c)
if failed or page_errors:
    sys.exit(1)
