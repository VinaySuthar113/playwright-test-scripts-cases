const fs = require('fs');
const { spawn } = require('child_process');

async function main() {
  const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  const userData = 'C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\cdp_node';
  const outPath = 'C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\links_dashboard_v5.png';

  const edge = spawn(edgePath, [
    '--headless=new',
    '--disable-gpu',
    '--remote-debugging-port=9222',
    `--user-data-dir=${userData}`,
    'about:blank'
  ]);

  try {
    let tabs = null;
    for (let i = 0; i < 15; i++) {
      try {
        const listRes = await fetch('http://127.0.0.1:9222/json');
        tabs = await listRes.json();
        if (tabs && tabs.length) break;
      } catch (e) {
        await new Promise(r => setTimeout(r, 500));
      }
    }
    const tab = tabs[0];
    const ws = new WebSocket(tab.webSocketDebuggerUrl);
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

    ws.addEventListener('message', (event) => {
      const msg = JSON.parse(event.data);
      if (msg.method === 'Runtime.consoleAPICalled') {
        console.log('[CONSOLE]', msg.params.type, msg.params.args.map(a => a.value || a.description));
      } else if (msg.method === 'Runtime.exceptionThrown') {
        console.log('[EXCEPTION]', msg.params.exceptionDetails.text, msg.params.exceptionDetails.exception);
      }
    });

    await send('Runtime.enable');
    await send('Page.enable');
    await send('Console.enable');
    await send('Emulation.setDeviceMetricsOverride', {
      width: 1440,
      height: 1024,
      deviceScaleFactor: 1,
      mobile: false
    });

    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/links' });

    // Poll until ready
    for (let i = 0; i < 20; i++) {
      const chk = await send('Runtime.evaluate', {
        expression: '({ store: typeof window.Store, pages: typeof window.Pages, readyState: document.readyState, app: document.getElementById("app") ? document.getElementById("app").innerHTML.length : 0 })',
        returnByValue: true
      });
      console.log('Poll', i, chk && chk.result ? chk.result.value : chk);
      if (chk && chk.result && chk.result.value && chk.result.value.store !== 'undefined') break;
      await new Promise(r => setTimeout(r, 500));
    }

    await new Promise(r => setTimeout(r, 1500));

    // Capture screenshot
    const shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(outPath, Buffer.from(shot.data, 'base64'));
    console.log('Saved screenshot to:', outPath);
    ws.close();
  } finally {
    edge.kill();
  }
}

main().catch(console.error);
