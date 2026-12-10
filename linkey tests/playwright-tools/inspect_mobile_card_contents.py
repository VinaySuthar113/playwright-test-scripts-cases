from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 390, 'height': 844})
    page.goto('http://localhost:8080/index.html#/u/vinaysuthar', timeout=10000)
    page.wait_for_timeout(500)
    
    links = page.query_selector_all('.bio-page__mobile-view .bio-link')
    for idx, l in enumerate(links):
        cls = page.evaluate('el => el.className', l)
        text_el = l.query_selector('.tile__text')
        thumb_el = l.query_selector('.tile__thumb')
        glyph_el = l.query_selector('.tile__glyph')
        title_el = l.query_selector('.tile__title')
        form_el = l.query_selector('.bio-form')
        
        box = l.bounding_box()
        t_box = title_el.bounding_box() if title_el else None
        th_box = thumb_el.bounding_box() if thumb_el else None
        gl_box = glyph_el.bounding_box() if glyph_el else None
        title_text = title_el.inner_text().strip() if title_el else ""
        
        print(f'{idx}: {cls.split()[-1]:15} | w={box["width"]:5.1f} | thumb={bool(thumb_el)} | glyph={bool(glyph_el)} | title={title_text[:20]!r} | has_form={bool(form_el)}')
        if glyph_el and thumb_el:
            print(f'   -> glyph display={page.evaluate("el => getComputedStyle(el).display", glyph_el)}, thumb display={page.evaluate("el => getComputedStyle(el).display", thumb_el)}')
    browser.close()
