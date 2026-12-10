from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(channel='msedge', headless=True)
    page = browser.new_page(viewport={'width': 340, 'height': 700})
    page.goto('http://127.0.0.1:5200/#/customize', wait_until='networkidle')
    page.locator('.mobile-preview-fab').click()
    page.wait_for_timeout(300)

    res = page.evaluate('''() => {
        const modal = document.querySelector('.modal');
        const mbody = document.querySelector('.modal__body');
        const prevBody = document.querySelector('.mobile-preview-modal-body');
        const phone = prevBody.querySelector('.phone');
        
        return {
            windowWidth: window.innerWidth,
            modal: {
                rect: modal.getBoundingClientRect(),
                style: {
                    width: window.getComputedStyle(modal).width,
                    maxWidth: window.getComputedStyle(modal).maxWidth,
                    padding: window.getComputedStyle(modal).padding,
                    margin: window.getComputedStyle(modal).margin,
                    overflow: window.getComputedStyle(modal).overflow
                }
            },
            mbody: {
                rect: mbody.getBoundingClientRect(),
                style: {
                    padding: window.getComputedStyle(mbody).padding,
                    overflow: window.getComputedStyle(mbody).overflow
                }
            },
            prevBody: {
                rect: prevBody.getBoundingClientRect(),
                style: {
                    padding: window.getComputedStyle(prevBody).padding,
                    width: window.getComputedStyle(prevBody).width,
                    alignItems: window.getComputedStyle(prevBody).alignItems,
                    overflow: window.getComputedStyle(prevBody).overflow
                }
            },
            phone: {
                rect: phone.getBoundingClientRect(),
                style: {
                    width: window.getComputedStyle(phone).width,
                    minWidth: window.getComputedStyle(phone).minWidth,
                    maxWidth: window.getComputedStyle(phone).maxWidth,
                    border: window.getComputedStyle(phone).border,
                    boxSizing: window.getComputedStyle(phone).boxSizing,
                    transform: window.getComputedStyle(phone).transform,
                    margin: window.getComputedStyle(phone).margin
                }
            }
        };
    }''')
    import pprint
    pprint.pprint(res)
    browser.close()
