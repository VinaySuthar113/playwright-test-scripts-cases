const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  const artifactDir = path.resolve('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121');

  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await page.goto('http://localhost:5200/#/settings', { waitUntil: 'networkidle' });
  await page.waitForTimeout(500);

  const scroller = page.locator('.scroller');
  if (await scroller.count() > 0) {
    await scroller.evaluate(el => el.scrollTop = el.scrollHeight);
  }
  await page.waitForTimeout(400);

  const keyInput = page.locator('#f-socialcrawl-key');
  console.log('SocialCrawl key input exists:', (await keyInput.count()) > 0);

  await page.screenshot({ path: path.join(artifactDir, 'qa_verify_settings_scrolled.png') });
  console.log('Saved qa_verify_settings_scrolled.png');

  await browser.close();
})();
