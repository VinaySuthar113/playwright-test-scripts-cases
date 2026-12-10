const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const context = await browser.newContext({
    viewport: { width: 390, height: 844 }, // iPhone 12/13/14 viewport
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1'
  });
  const page = await context.newPage();

  // Navigate to public bio page
  await page.goto('http://localhost:8080/index.html#/u/vinaysuthar', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);

  // Take screenshot of mobile bio page
  const screenshotPath = path.join(__dirname, '..', 'test_mobile_fixed.png');
  await page.screenshot({ path: screenshotPath, fullPage: true });
  console.log('Mobile screenshot saved to:', screenshotPath);

  // Check that no element has both thumbnail and glyph displayed
  const links = await page.$$('.bio-link');
  console.log(`Found ${links.length} bio links on page.`);

  let doubleIconFound = 0;
  for (let i = 0; i < links.length; i++) {
    const link = links[i];
    const thumbVisible = await link.$eval('.tile__thumb', el => {
      const style = window.getComputedStyle(el);
      return style && style.display !== 'none' && style.visibility !== 'hidden';
    }).catch(() => false);

    const glyphVisible = await link.$eval('.tile__glyph', el => {
      const style = window.getComputedStyle(el);
      return style && style.display !== 'none' && style.visibility !== 'hidden';
    }).catch(() => false);

    if (thumbVisible && glyphVisible) {
      doubleIconFound++;
      const text = await link.innerText();
      console.warn(`Card ${i} has BOTH thumb and glyph visible:`, text.replace(/\n/g, ' '));
    }
  }

  console.log(`Double icon count: ${doubleIconFound}`);

  await browser.close();
})();
