const { chromium } = require('playwright');
const path = require('path');
const http = require('http');
const fs = require('fs');

// Start local static server
const rootDir = 'C:\\Users\\Vinay Suthar\\OneDrive\\Documents\\Default Project\\linkey';
const mimeTypes = {
  '.html': 'text/html',
  '.js': 'application/javascript',
  '.css': 'text/css',
  '.json': 'application/json',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.svg': 'image/svg+xml',
  '.woff': 'font/woff',
  '.woff2': 'font/woff2',
  '.ttf': 'font/ttf'
};

const server = http.createServer((req, res) => {
  let reqPath = decodeURI(req.url.split('?')[0]);
  if (reqPath === '/' || reqPath === '') reqPath = '/index.html';
  const filePath = path.join(rootDir, reqPath);
  if (fs.existsSync(filePath) && fs.statSync(filePath).isFile()) {
    const ext = path.extname(filePath).toLowerCase();
    res.writeHead(200, { 'Content-Type': mimeTypes[ext] || 'application/octet-stream' });
    fs.createReadStream(filePath).pipe(res);
  } else {
    res.writeHead(404);
    res.end('Not found');
  }
});

const PORT = 3891;
server.listen(PORT, async () => {
  console.log(`Server listening on http://localhost:${PORT}`);
  try {
    const browser = await chromium.launch({
      channel: 'msedge',
      headless: true
    });

    // 1. Desktop Viewport
    const page = await browser.newPage({ viewport: { width: 1440, height: 900 } });
    await page.goto(`http://localhost:${PORT}/#/customize`, { waitUntil: 'networkidle' });
    await page.waitForTimeout(1000);

    // Screenshot Customize page with Customizable themes
    await page.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_themes_customizable_desktop.png', fullPage: true });
    console.log('Captured qa_verify_themes_customizable_desktop.png');

    // Switch to Curated subtab
    const curatedBtn = await page.$('button[data-subtab="curated"]');
    if (curatedBtn) {
      await curatedBtn.click();
      await page.waitForTimeout(500);
      await page.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_themes_curated_desktop.png', fullPage: true });
      console.log('Captured qa_verify_themes_curated_desktop.png');
    }

    // Test clicking several themes and screenshotting the phone preview
    const themesToTest = ['hadalpelagic', 'checkmate', 'dojo', 'gameboy', 'shadow_realm', 'bistro'];
    for (const th of themesToTest) {
      await page.evaluate((themeKey) => {
        if (window.Store && window.Store.setTheme) {
          window.Store.setTheme(themeKey);
          if (window.renderApp) window.renderApp();
        }
      }, th);
      await page.waitForTimeout(600);
      const phoneElem = await page.$('.phone, .preview-phone-figma');
      if (phoneElem) {
        await phoneElem.screenshot({ path: `C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_preview_${th}.png` });
        console.log(`Captured preview for ${th}`);
      }
    }

    // 2. Mobile Viewport (Responsive check on 390x844 iPhone 12/13/14)
    const mobilePage = await browser.newPage({ viewport: { width: 390, height: 844 }, isMobile: true });
    await mobilePage.goto(`http://localhost:${PORT}/#/customize`, { waitUntil: 'networkidle' });
    await mobilePage.waitForTimeout(800);
    await mobilePage.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_customize_mobile.png', fullPage: true });
    console.log('Captured qa_verify_customize_mobile.png');

    // Links page on mobile
    await mobilePage.goto(`http://localhost:${PORT}/#/links`, { waitUntil: 'networkidle' });
    await mobilePage.waitForTimeout(800);
    await mobilePage.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_links_mobile_clean.png', fullPage: true });
    console.log('Captured qa_verify_links_mobile_clean.png');

    // Public page on mobile
    await mobilePage.goto(`http://localhost:${PORT}/u/vinay`, { waitUntil: 'networkidle' });
    await mobilePage.waitForTimeout(800);
    await mobilePage.screenshot({ path: 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/qa_verify_public_mobile.png', fullPage: true });
    console.log('Captured qa_verify_public_mobile.png');

    await browser.close();
    server.close();
    console.log('Visual QA complete!');
  } catch (err) {
    console.error('QA Error:', err);
    server.close();
    process.exit(1);
  }
});
