const { spawn } = require('child_process');
const fs = require('fs');

async function test() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new', '--disable-gpu', '--remote-debugging-port=9234',
    'about:blank'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9234/json');
    const tabs = await res.json();
    const pageTab = tabs.find(t => t.type === 'page');

    const ws = new WebSocket(pageTab.webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r);
    let id = 1;
    function send(m, p = {}) {
      return new Promise(r => {
        const i = id++;
        const h = e => { const msg = JSON.parse(e.data); if (msg.id === i) { ws.removeEventListener('message', h); r(msg.result); } };
        ws.addEventListener('message', h);
        ws.send(JSON.stringify({ id: i, method: m, params: p }));
      });
    }

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Emulation.setDeviceMetricsOverride', { width: 1440, height: 1024, deviceScaleFactor: 1, mobile: false });
    
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/login' });
    await new Promise(r => setTimeout(r, 1500));

    // Sign in by setting state with userId so cloud doesn't kick us out:
    const loginRes = await send('Runtime.evaluate', {
      expression: `
        (function() {
          Store.state.auth.signedIn = true;
          Store.state.auth.onboarded = true;
          Store.state.auth.userId = "demo-user";
          Store.commit();
          location.hash = "#/links";
        })()
      `,
      returnByValue: true
    });
    await new Promise(r => setTimeout(r, 1500));

    const check = await send('Runtime.evaluate', {
      expression: `
        (function() {
          function r(sel) {
            const el = document.querySelector(sel);
            if (!el) return { sel: sel, found: false };
            const b = el.getBoundingClientRect();
            return { sel: sel, found: true, left: Math.round(b.left), top: Math.round(b.top), width: Math.round(b.width), height: Math.round(b.height) };
          }
          return {
            hash: location.hash,
            title: document.title,
            elements: [
              r('.sidebar'),
              r('.main'),
              r('.main--links'),
              r('.main-column'),
              r('.topbar'),
              r('.profile-card'),
              r('.profile-card .add-btn'),
              r('.list-toolbar'),
              r('.link-card'),
              r('.preview-rail'),
              r('.preview-phone-figma'),
              r('.preview-phone-img')
            ]
          };
        })()
      `,
      returnByValue: true
    });
    console.log('Logged in check:\n', JSON.stringify(check.result.value, null, 2));

    const shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/logged_in_live.png', Buffer.from(shot.data, 'base64'));
    console.log('Saved logged_in_live.png');

    ws.close();
  } finally {
    edge.kill();
  }
}
test().catch(console.error);
