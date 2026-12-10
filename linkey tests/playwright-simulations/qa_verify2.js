const { chromium } = require('playwright');
const path = require('path');

(async () => {
  const browser = await chromium.launch({ channel: 'msedge', headless: true });
  const artifactDir = path.resolve('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121');

  // 1. Mobile Login Screen (Logged out)
  const mobileContext = await browser.newContext({
    viewport: { width: 390, height: 844 },
    userAgent: 'Mozilla/5.0 (iPhone; CPU iPhone OS 16_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.5 Mobile/15E148 Safari/604.1'
  });
  const page1 = await mobileContext.newPage();
  await page1.goto('http://localhost:5200/#/login', { waitUntil: 'networkidle' });
  // Sign out in local storage
  await page1.evaluate(() => {
    try {
      localStorage.setItem('linkey_state_v18_10', JSON.stringify({
        auth: { signedIn: false, provider: null, onboarded: false }
      }));
    } catch(e) {}
  });
  await page1.goto('http://localhost:5200/#/login', { waitUntil: 'networkidle' });
  await page1.waitForTimeout(600);
  await page1.screenshot({ path: path.join(artifactDir, 'qa_verify_login_logged_out.png') });
  console.log('Saved qa_verify_login_logged_out.png');

  // 2. Settings full page
  const desktopContext = await browser.newContext({ viewport: { width: 1280, height: 800 } });
  const page2 = await desktopContext.newPage();
  await page2.goto('http://localhost:5200/#/settings', { waitUntil: 'networkidle' });
  await page2.waitForTimeout(500);
  await page2.evaluate(() => window.scrollTo(0, document.body.scrollHeight));
  await page2.waitForTimeout(300);
  await page2.screenshot({ path: path.join(artifactDir, 'qa_verify_settings_bottom.png') });
  console.log('Saved qa_verify_settings_bottom.png');

  await browser.close();
  console.log('Done.');
})();
