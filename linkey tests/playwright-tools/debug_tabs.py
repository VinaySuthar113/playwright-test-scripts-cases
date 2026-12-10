from playwright.sync_api import sync_playwright

def test():
    with sync_playwright() as p:
        browser = p.chromium.launch(channel="msedge", headless=True)
        page = browser.new_page(viewport={"width": 1440, "height": 900})
        page.goto("http://127.0.0.1:5200/#/customize", wait_until="networkidle")
        page.wait_for_timeout(1000)
        print("URL:", page.url)
        print("Buttons with data-tab:", page.locator("button[data-tab]").count())
        for el in page.locator("button[data-tab]").all():
            print("Button:", el.get_attribute("data-tab"), el.inner_text())
        browser.close()

if __name__ == "__main__":
    test()
