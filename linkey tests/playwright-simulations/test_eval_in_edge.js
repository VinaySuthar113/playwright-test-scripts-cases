const { spawn } = require('child_process');

async function run() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new', '--remote-debugging-port=9222',
    '--user-data-dir=C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\cdp_node',
    'http://127.0.0.1:5200/'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1500));
    const res = await fetch('http://127.0.0.1:9222/json');
    const tabs = await res.json();
    const ws = new WebSocket(tabs[0].webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r);

    ws.onmessage = (e) => {
      const msg = JSON.parse(e.data);
      if (msg.id === 2) {
        console.log('MSG 2:', JSON.stringify(msg, null, 2));
      }
    };

    ws.send(JSON.stringify({ id: 1, method: 'Runtime.enable' }));
    ws.send(JSON.stringify({
      id: 2,
      method: 'Runtime.evaluate',
      params: {
        expression: `
          (async function() {
            try {
              const res = await fetch('/assets/js/pages.js?v=2026.11.03-figma-exact-v5');
              const text = await res.text();
              eval(text);
              return { success: true, pages: typeof window.Pages };
            } catch(e) {
              return { error: e.message, stack: e.stack };
            }
          })()
        `,
        awaitPromise: true,
        returnByValue: true
      }
    }));
    await new Promise(r => setTimeout(r, 2000));
    ws.close();
  } finally {
    edge.kill();
  }
}
run().catch(console.error);
