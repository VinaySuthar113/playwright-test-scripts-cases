const { sync_playwright } = require('playwright');
const fs = require('fs');

(async () => {
  const { chromium } = require('playwright');
  const browser = await chromium.launch({ channel: 'msedge', headless: true });

  // 1. Desktop Mode Links view (with viewTab = 'links')
  const page = await browser.newPage({ viewport: { width: 1366, height: 768 } });
  await page.goto('http://localhost:8080/#/links');
  await page.waitForTimeout(2000);

  // Click desktop device toggle
  const desktopBtn = await page.$('button[data-device="desktop"]');
  if (desktopBtn) await desktopBtn.click();
  await page.waitForTimeout(1000);

  await page.screenshot({ path: 'verified_links_desktop_links_tab.png' });
  console.log('Captured: verified_links_desktop_links_tab.png');

  // 2. Click Shop tab in rail or mockup
  const shopTabBtn = await page.$('.rail-view-toggle button[data-tab="shop"]');
  if (shopTabBtn) {
    await shopTabBtn.click();
    await page.waitForTimeout(1000);
    await page.screenshot({ path: 'verified_links_desktop_shop_tab.png' });
    console.log('Captured: verified_links_desktop_shop_tab.png');
  }

  // 3. Test Public Bio page with new bubblegum toggle styling
  await page.goto('http://localhost:8080/#/u/vinaysuthar');
  await page.waitForTimeout(2000);
  await page.screenshot({ path: 'verified_public_bio_desktop.png' });
  console.log('Captured: verified_public_bio_desktop.png');

  // Click Shop tab on public page
  const bioShopTab = await page.$('.desktop-bento__view-tab[data-tab="shop"]');
  if (bioShopTab) {
    await bioShopTab.click();
    await page.waitForTimeout(1000);
    await page.screenshot({ path: 'verified_public_bio_shop_view.png' });
    console.log('Captured: verified_public_bio_shop_view.png');
  }

  await browser.close();
  console.log('All verification screenshots complete.');
})();
