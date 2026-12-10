const { spawn } = require('child_process');
const fs = require('fs');

async function test() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new', '--disable-gpu', '--remote-debugging-port=9233',
    'about:blank'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9233/json');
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
    
    // First, go to root to initialize Store
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/' });
    await new Promise(r => setTimeout(r, 1500));

    // Evaluate in page context:
    const evalResult = await send('Runtime.evaluate', {
      expression: `
        (function() {
          return {
            title: document.title,
            hash: location.hash,
            appHtmlLen: document.getElementById('app') ? document.getElementById('app').innerHTML.length : -1,
            bodySnippet: document.body.innerHTML.slice(0, 400)
          };
        })()
      `,
      returnByValue: true
    });
    console.log('Page eval at /:', JSON.stringify(evalResult.result.value, null, 2));

    const shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync('C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/fresh_edge.png', Buffer.from(shot.data, 'base64'));
    console.log('Screenshot saved to fresh_edge.png');

    ws.close();
  } finally {
    edge.kill();
  }
}
test().catch(console.error);
