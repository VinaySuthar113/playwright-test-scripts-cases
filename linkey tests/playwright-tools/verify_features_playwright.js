const { chromium } = require('playwright');

(async () => {
  const browser = await chromium.launch({ headless: true });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });

  console.log('Navigating to http://localhost:8080/#/links...');
  await page.goto('http://localhost:8080/#/links', { waitUntil: 'networkidle' });
  await page.waitForTimeout(1000);

  // 1. Check Tip Jar modal viewport height and scrollability
  console.log('Opening Tip Jar modal...');
  const tipBtn = await page.$('[data-action="open-tip-jar"]');
  if (tipBtn) {
    await tipBtn.click();
    await page.waitForTimeout(500);
    const modalBox = await page.$('.modal');
    if (modalBox) {
      const box = await modalBox.boundingBox();
      console.log('Tip Modal Bounding Box:', box);
      await page.screenshot({ path: 'verified_tip_modal_scroll.png' });
    }
    const closeBtn = await page.$('[data-action="close-modal"]');
    if (closeBtn) await closeBtn.click();
    await page.waitForTimeout(500);
  }

  // 2. Navigate to Insight page and inspect Device Breakdown
  console.log('Navigating to http://localhost:8080/#/insight...');
  await page.goto('http://localhost:8080/#/insight', { waitUntil: 'networkidle' });
  await page.waitForTimeout(800);
  await page.screenshot({ path: 'verified_insight_devices.png', fullPage: true });

  console.log('Screenshots captured successfully!');
  await browser.close();
})();
