const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
  await page.goto('http://localhost:8080/#/links');
  await page.waitForTimeout(1000);

  const phoneToggle = await page.$('.phone__view-toggle');
  const bentoToggle = await page.$('.desktop-bento-header-toggle-row');
  const previewDesktopWrap = await page.$('.preview-desktop-wrap');
  const previewRail = await page.$('.preview-rail');

  const shopData = await page.evaluate(() => {
    const S = window.STORE;
    return {
      shop: S ? S.state.shop : null,
      products: S ? S.state.products : null,
      ui: S ? S.state.ui : null
    };
  });

  console.log('phoneToggle found:', !!phoneToggle);
  console.log('bentoToggle found:', !!bentoToggle);
  console.log('previewDesktopWrap found:', !!previewDesktopWrap);
  console.log('previewRail found:', !!previewRail);
  console.log('shopData:', JSON.stringify(shopData, null, 2));

  await page.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/preview_links_page.png' });
  await browser.close();
})();
