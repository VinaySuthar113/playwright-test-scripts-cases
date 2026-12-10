const { spawn } = require('child_process');

async function test() {
  const edge = spawn('C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe', [
    '--headless=new', '--disable-gpu', '--remote-debugging-port=9231',
    'about:blank'
  ]);
  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9231/json');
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

    ws.addEventListener('message', e => {
      const msg = JSON.parse(e.data);
      if (msg.method === 'Network.responseReceived') {
        console.log('HTTP', msg.params.response.status, msg.params.response.url);
      }
      if (msg.method === 'Network.loadingFailed') {
        console.log('FAIL', msg.params.errorText, msg.params.type);
      }
    });

    await send('Network.enable');
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/' });
    await new Promise(r => setTimeout(r, 2000));

    ws.close();
  } finally {
    edge.kill();
  }
}
test().catch(console.error);
