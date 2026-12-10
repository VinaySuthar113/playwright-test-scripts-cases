const puppeteer = require('puppeteer-core');
const fs = require('fs');

(async () => {
  let browser;
  try {
    const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
    browser = await puppeteer.launch({
      executablePath: edgePath,
      headless: true,
      args: ['--no-sandbox', '--disable-setuid-sandbox']
    });
    const page = await browser.newPage();
    await page.setViewport({ width: 1440, height: 900 });

    const localUrl = 'file:///C:/Users/Vinay%20Suthar/OneDrive/Documents/Default%20Project/linkey/index.html#/links';
    await page.goto(localUrl, { waitUntil: 'networkidle0' });
    await new Promise(r => setTimeout(r, 1000));

    // Capture screenshot of links page with reorder & block size controls
    await page.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/custom_layout_controls_verified.png' });
    console.log('Saved custom_layout_controls_verified.png');
  } catch (err) {
    console.error('Error:', err);
  } finally {
    if (browser) await browser.close();
  }
})();
