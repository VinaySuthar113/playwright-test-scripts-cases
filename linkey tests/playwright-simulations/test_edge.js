const fs = require('fs');
const { spawn } = require('child_process');

async function test() {
  const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  const userData = 'C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\cdp_test';
  const edge = spawn(edgePath, [
    '--headless=new',
    '--disable-gpu',
    '--remote-debugging-port=9223',
    `--user-data-dir=${userData}`,
    'about:blank'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9223/json');
    const tabs = await res.json();
    const ws = new WebSocket(tabs[0].webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r);

    let id = 1;
    function send(method, params = {}) {
      return new Promise((resolve) => {
        const msgId = id++;
        const handler = (event) => {
          const res = JSON.parse(event.data);
          if (res.id === msgId) {
            ws.removeEventListener('message', handler);
            resolve(res.result);
          }
        };
        ws.addEventListener('message', handler);
        ws.send(JSON.stringify({ id: msgId, method, params }));
      });
    }

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Emulation.setDeviceMetricsOverride', {
      width: 1440,
      height: 1024,
      deviceScaleFactor: 1,
      mobile: false
    });

    await send('Page.navigate', { url: 'http://127.0.0.1:5200/' });
    await new Promise(r => setTimeout(r, 1000));

    // Seed state in Store via localStorage with key 'linkey.state.v1'
    await send('Runtime.evaluate', {
      expression: `
        (function() {
          const defaultState = Store.defaultState ? Store.defaultState() : Store.state;
          defaultState.auth.signedIn = true;
          defaultState.auth.onboarded = true;
          localStorage.setItem('linkey.state.v1', JSON.stringify(defaultState));
        })()
      `
    });

    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/links' });
    await new Promise(r => setTimeout(r, 2000));

    const check = await send('Runtime.evaluate', {
      expression: `
        (function() {
          try {
            return {
              hash: location.hash,
              appHtmlLen: document.getElementById('app') ? document.getElementById('app').innerHTML.length : -1,
              previewRail: !!document.querySelector('.preview-rail'),
              previewRailRect: document.querySelector('.preview-rail') ? document.querySelector('.preview-rail').getBoundingClientRect() : null,
              mainLinks: !!document.querySelector('.main--links'),
              mainLinksRect: document.querySelector('.main--links') ? document.querySelector('.main--links').getBoundingClientRect() : null,
              sidebarRect: document.querySelector('.sidebar') ? document.querySelector('.sidebar').getBoundingClientRect() : null
            };
          } catch(e) {
            return { error: e.message };
          }
        })()
      `,
      returnByValue: true
    });
    console.log('DOM check:', JSON.stringify(check, null, 2));

    const shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync('C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\real_live_1440.png', Buffer.from(shot.data, 'base64'));
    console.log('Saved real_live_1440.png');

    ws.close();
  } finally {
    edge.kill();
  }
}
test().catch(console.error);
