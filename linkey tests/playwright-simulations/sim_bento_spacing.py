import json
from playwright.sync_api import sync_playwright

seed = {
    "seedVersion": 5,
    "user": {"name": "Varsha Suthar", "handle": "varshasuthar", "email": "v@linkey.app", "avatar": "assets/images/user_avatar_default.png"},
    "auth": {"signedIn": True, "provider": "local", "onboarded": True, "since": 1700000000000, "userId": "u1", "email": "v@linkey.app", "cloud": False},
    "profile": {"title": "Varsha Suthar", "bio": "Artist & Creator", "theme": "sakura", "layout": "bento", "desktopLayout": "bento", "style": {}, "socials": ["youtube", "facebook"], "platforms": ["youtube", "facebook"]},
    "links": [
        {"id": "l1", "kind": "video", "title": "YouTube", "url": "https://youtube.com/channel/UCg8mi_cg", "active": True},
        {"id": "l2", "kind": "link", "title": "Facebook", "url": "https://m.facebook.com/Artisticvashu04/", "active": True}
    ],
    "shop": {"public": False, "items": []}, "products": [], "contacts": [], "posts": [], "shortLinks": [], "rules": [], "collections": [], "notifications": [],
    "settings": {"domain": "linkey.app/varshasuthar"}, "stats": {}, "ui": {"previewDevice": "desktop"}
}

with sync_playwright() as p:
    b = p.chromium.launch(executable_path=r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", headless=True)
    c = b.new_context(viewport={"width": 1366, "height": 800})
    pg = c.new_page()
    sj = json.dumps(seed)
    c.add_init_script(f"if (!localStorage.getItem('linkey.state.v1')) localStorage.setItem('linkey.state.v1', {json.dumps(sj)}); localStorage.setItem('linkey_onboarding_completed', 'true');")
    pg.goto("http://localhost:8080/#/links", wait_until="domcontentloaded")
    pg.wait_for_timeout(300)
    pg.evaluate("""() => {
        window.Store.state.profile.desktopLayout = 'bento';
        window.Store.state.profile.layout = 'bento';
        const cur = (window.Store.state.links || []).slice();
        cur.slice(2).forEach(l => window.Store.updateLink(l.id, { active: false }));
        window.Store.commit();
    }""")
    pg.reload(wait_until="domcontentloaded")
    pg.wait_for_timeout(300)
    for route in ["#/links", "#/customize", "#/u/varshasuthar"]:
        pg.goto("http://localhost:8080/" + route, wait_until="domcontentloaded")
        pg.wait_for_timeout(400)
        m = pg.evaluate("""() => {
            const mock = document.querySelector('.desktop-tablet-mockup');
            const tiles = Array.from(document.querySelectorAll('.desktop-bento-tile'));
            const mb = mock.getBoundingClientRect();
            const maxTileBottom = Math.max(...tiles.map(t => t.getBoundingClientRect().bottom));
            const prof = document.querySelector('.desktop-bento-tile--profile').getBoundingClientRect();
            const l1 = tiles[1].getBoundingClientRect();
            const l2 = tiles[2].getBoundingClientRect();
            return {
                mockW: Math.round(mb.width),
                mockH: Math.round(mb.height),
                bottomGap: Math.round(mb.bottom - maxTileBottom),
                profWidth: Math.round(prof.width),
                profHeight: Math.round(prof.height),
                linksSameRow: Math.abs(l1.top - l2.top) < 5,
                allThreeSameRow: Math.abs(prof.top - l1.top) < 5 && Math.abs(l1.top - l2.top) < 5
            };
        }""")
        print("bento", route, m)
        assert m["bottomGap"] <= 40, f"Bottom gap too large on {route}: {m}"
        assert m["profWidth"] <= 450, f"Profile card stretched too wide on {route}: {m}"
        if route == "#/u/varshasuthar":
            assert m["allThreeSameRow"], f"Expected 3-col balanced row on bio: {m}"
        else:
            assert not m["linksSameRow"], f"Expected stacked column 2 on narrow preview: {m}"

    # Verify Grid mode card height parity and single background texture layer on /u/varshasuthar
    pg.evaluate("window.Store.state.profile.desktopLayout = 'grid'; window.Store.commit();")
    pg.reload(wait_until="domcontentloaded")
    pg.wait_for_timeout(400)
    grid_metrics = pg.evaluate("""() => {
        const cards = Array.from(document.querySelectorAll('.desktop-grid-card'));
        const heights = cards.map(c => Math.round(c.getBoundingClientRect().height));
        const dupTex = document.querySelector('.bio-page .desktop-preview__texture-layer');
        return {
            heights,
            heightDiff: Math.max(...heights) - Math.min(...heights),
            dupTexHidden: !dupTex || getComputedStyle(dupTex).display === 'none'
        };
    }""")
    print("grid #/u/varshasuthar", grid_metrics)
    assert grid_metrics["heightDiff"] <= 2, f"Grid heights uneven: {grid_metrics}"
    assert grid_metrics["dupTexHidden"], f"Duplicate texture layer visible: {grid_metrics}"
    b.close()
print("BENTO_AND_GRID_OK")
