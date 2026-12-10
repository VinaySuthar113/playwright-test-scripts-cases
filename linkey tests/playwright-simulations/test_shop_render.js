const { spawn } = require('child_process');

async function test() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new',
    '--disable-gpu',
    '--remote-debugging-port=9362',
    '--user-data-dir=C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/cdp_test_rects_clean',
    '--window-size=1440,1024',
    'about:blank'
  ]);
  await new Promise(r => setTimeout(r, 1000));
  const res = await fetch('http://127.0.0.1:9362/json');
  const tabs = await res.json();
  const tab = tabs.find(t => t.type === 'page' && !t.url.startsWith('chrome-extension') && !t.url.startsWith('edge://')) || tabs[0];
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  let id = 1;
  const send = (m, p) => new Promise(resolve => {
    const cur = id++;
    const h = e => {
      const d = JSON.parse(e.data);
      if (d.id === cur) { ws.removeEventListener('message', h); resolve(d.result); }
    };
    ws.addEventListener('message', h);
    ws.send(JSON.stringify({ id: cur, method: m, params: p }));
  });
  await send('Page.enable');
  await send('Runtime.enable');
  await send('Emulation.setDeviceMetricsOverride', {
    width: 1440,
    height: 1024,
    deviceScaleFactor: 1,
    mobile: false
  });
  await send('Page.navigate', { url: 'http://127.0.0.1:5200/' });
  await new Promise(r => setTimeout(r, 1500));
  await send('Runtime.evaluate', {
    expression: 'Store.state.auth.signedIn = true; Store.state.user.onboarded = true; Store.commit(); location.hash = "#/shop";'
  });
  await new Promise(r => setTimeout(r, 1200));

  const rects = await send('Runtime.evaluate', {
    expression: `JSON.stringify({
      header: document.querySelector('.shop-fixed-header') ? document.querySelector('.shop-fixed-header').getBoundingClientRect() : null,
      btn: document.querySelector('.shop-add-btn') ? document.querySelector('.shop-add-btn').getBoundingClientRect() : null,
      scroller: document.querySelector('.shop-scroller') ? document.querySelector('.shop-scroller').getBoundingClientRect() : null,
      card: document.querySelector('.shop-card') ? document.querySelector('.shop-card').getBoundingClientRect() : null
    })`
  });
  console.log('CLEAN RECTS:', JSON.parse(rects.result.value));

  const shot = await send('Page.captureScreenshot', { format: 'png' });
  const fs = require('fs');
  fs.writeFileSync('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/verify_shop_clean_fixed.png', Buffer.from(shot.data, 'base64'));
  console.log('Saved verify_shop_clean_fixed.png, size:', shot.data.length);

  ws.close();
  edge.kill();
}
test().catch(console.error);
