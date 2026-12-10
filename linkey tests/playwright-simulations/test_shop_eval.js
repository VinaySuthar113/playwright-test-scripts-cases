async function test() {
  const tabs = await (await fetch('http://127.0.0.1:9222/json')).json();
  const tab = tabs.find(t => t.type === 'page' && !t.url.startsWith('edge://')) || tabs[0];
  const ws = new WebSocket(tab.webSocketDebuggerUrl);
  await new Promise(r => ws.onopen = r);
  let id = 1;
  const send = (method, params = {}) => new Promise((res, rej) => {
    const cur = id++;
    const h = (m) => {
      const d = JSON.parse(m.data);
      if (d.id === cur) { ws.removeEventListener('message', h); d.error ? rej(d.error) : res(d.result); }
    };
    ws.addEventListener('message', h);
    ws.send(JSON.stringify({ id: cur, method, params }));
  });

  await send('Page.enable');
  await send('Runtime.enable');

  ws.addEventListener('message', (m) => {
    const d = JSON.parse(m.data);
    if (d.method === 'Runtime.consoleAPICalled' || d.method === 'Runtime.exceptionThrown') {
      console.log('BROWSER EVENT:', JSON.stringify(d.params));
    }
  });

  await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/shop' });
  await new Promise(r => setTimeout(r, 800));

  const res = await send('Runtime.evaluate', {
    expression: 'document.body.innerHTML'
  });
  console.log('Body length:', res.result.value ? res.result.value.length : 0);
  console.log('Body start:', res.result.value ? res.result.value.substring(0, 300) : 'null');

  ws.close();
}
test().catch(console.error);
