const { spawn } = require('child_process');

async function test() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new', '--disable-gpu', '--remote-debugging-port=9230',
    'about:blank'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9230/json');
    const tabs = await res.json();
    const ws = new WebSocket(tabs[0].webSocketDebuggerUrl);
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
    await send('Emulation.setDeviceMetricsOverride', { width: 1440, height: 1024, deviceScaleFactor: 1, mobile: false });
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/' });
    await new Promise(r => setTimeout(r, 1000));

    // Sign in and set seedVersion
    await send('Runtime.evaluate', {
      expression: `
        (function() {
          const s = Store.defaultState ? Store.defaultState() : Store.state;
          s.auth.signedIn = true;
          s.auth.onboarded = true;
          s.seedVersion = 2;
          localStorage.setItem('linkey.state.v1', JSON.stringify(s));
          location.hash = '#/links';
          location.reload();
        })()
      `
    });
    await new Promise(r => setTimeout(r, 2000));

    // Force render links if needed
    const rects = await send('Runtime.evaluate', {
      expression: `
        (function() {
          // If at login, manually sign in via Store
          if (!Store.isSignedIn()) {
            Store.state.auth.signedIn = true;
            Store.state.auth.onboarded = true;
            Store.commit();
            location.hash = '#/links';
          }
          if (document.getElementById('app').innerHTML.length < 100) {
            document.getElementById('app').innerHTML = Pages.render('links');
          }
          function r(sel) {
            const el = document.querySelector(sel);
            if (!el) return { sel: sel, found: false };
            const b = el.getBoundingClientRect();
            const cs = window.getComputedStyle(el);
            return {
              sel: sel,
              found: true,
              left: Math.round(b.left),
              top: Math.round(b.top),
              width: Math.round(b.width),
              height: Math.round(b.height),
              display: cs.display,
              position: cs.position
            };
          }
          return [
            r('.sidebar'),
            r('.main'),
            r('.main--links'),
            r('.main-column'),
            r('.scroller'),
            r('.links-col'),
            r('.profile-card'),
            r('.profile-card .add-btn'),
            r('.preview-rail'),
            r('.preview-phone-figma'),
            r('.preview-phone-img')
          ];
        })()
      `,
      returnByValue: true
    });
    console.log('Detailed Rects:\n', JSON.stringify(rects, null, 2));

    const shot = await send('Page.captureScreenshot', { format: 'png' });
    const fs = require('fs');
    fs.writeFileSync('C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\inspected_live.png', Buffer.from(shot.data, 'base64'));
    console.log('Saved inspected_live.png');

    ws.close();
  } finally {
    edge.kill();
  }
}
test().catch(console.error);
