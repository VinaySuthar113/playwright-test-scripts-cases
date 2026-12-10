const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  const artifactDir = path.resolve('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121');

  // 1. Mobile Login Screen
  const mobileContext = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page1 = await mobileContext.newPage();
  await page1.goto('http://localhost:5200/#/login', { waitUntil: 'networkidle' });
  await page1.waitForTimeout(500);
  await page1.screenshot({ path: path.join(artifactDir, 'qa_verify_login_mobile.png') });
  console.log('Saved qa_verify_login_mobile.png');

  // 2. Mobile Links Screen
  const page2 = await mobileContext.newPage();
  await page2.goto('http://localhost:5200/#/links', { waitUntil: 'networkidle' });
  await page2.waitForTimeout(500);
  await page2.screenshot({ path: path.join(artifactDir, 'qa_verify_links_mobile.png') });
  console.log('Saved qa_verify_links_mobile.png');

  // 3. Desktop Add Popup (Search bar verify)
  const desktopContext = await browser.newContext({ viewport: { width: 1280, height: 800 } });
  const page3 = await desktopContext.newPage();
  await page3.goto('http://localhost:5200/#/links', { waitUntil: 'networkidle' });
  await page3.waitForTimeout(500);
  // Click Add link button
  const addBtn = page3.locator('[data-action="add-link"]').first();
  if (await addBtn.isVisible()) {
    await addBtn.click();
    await page3.waitForTimeout(500);
    await page3.screenshot({ path: path.join(artifactDir, 'qa_verify_add_popup.png') });
    console.log('Saved qa_verify_add_popup.png');
  }

  // 4. Desktop Settings Page (SocialCrawl card verify)
  const page4 = await desktopContext.newPage();
  await page4.goto('http://localhost:5200/#/settings', { waitUntil: 'networkidle' });
  await page4.waitForTimeout(500);
  await page4.screenshot({ path: path.join(artifactDir, 'qa_verify_settings_socialcrawl.png') });
  console.log('Saved qa_verify_settings_socialcrawl.png');

  await browser.close();
  console.log('All QA screenshots captured successfully.');
})();
