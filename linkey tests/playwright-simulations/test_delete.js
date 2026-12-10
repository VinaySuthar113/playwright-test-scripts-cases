const fs = require('fs');
const { spawn } = require('child_process');
const path = require('path');

const outDir = 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/captures_links';

async function testDelete() {
  const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  const userData = 'C:/Users/Vinay Suthar/.gemini/antigravity/brain/f3b76da2-d5f7-4897-b649-ca9081ff4121/scratch/cdp_fresh_test';
  const port = 9240;

  const edge = spawn(edgePath, [
    '--headless=new',
    '--disable-gpu',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-sync',
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${userData}`,
    '--hide-scrollbars',
    '--window-size=1440,1024',
    'about:blank'
  ]);

  try {
    let tabs = null;
    for (let i = 0; i < 30; i++) {
      try {
        const listRes = await fetch(`http://127.0.0.1:${port}/json`);
        tabs = await listRes.json();
        if (tabs && tabs.length) break;
      } catch (e) {
        await new Promise(r => setTimeout(r, 300));
      }
    }
    const tab = tabs.find(t => t.type === 'page' && !t.url.startsWith('edge://')) || tabs[0];
    const ws = new WebSocket(tab.webSocketDebuggerUrl);
    await new Promise(r => ws.onopen = r);

    let id = 1;
    function send(method, params = {}) {
      return new Promise((resolve, reject) => {
        const msgId = id++;
        const handler = (event) => {
          const res = JSON.parse(event.data);
          if (res.id === msgId) {
            ws.removeEventListener('message', handler);
            if (res.error) reject(res.error);
            else resolve(res.result);
          }
        };
        ws.addEventListener('message', handler);
        ws.send(JSON.stringify({ id: msgId, method, params }));
      });
    }

    await send('Page.enable');
    await send('Network.enable');
    await send('Network.clearBrowserCache');

    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/links' });
    await new Promise(r => setTimeout(r, 1800));

    // Test clicking the trash icon directly
    const evalRes = await send('Runtime.evaluate', {
      expression: `
        (() => {
          const delBtn = document.querySelector('.link-card__action-btn--delete');
          if (delBtn) {
            delBtn.click();
            return 'clicked delete button: ' + delBtn.getAttribute('data-action');
          }
          return 'delBtn not found';
        })()
      `,
      returnByValue: true
    });
    console.log('Eval result:', evalRes.result.value);

    await new Promise(r => setTimeout(r, 800));

    await send('Emulation.setDeviceMetricsOverride', {
      width: 1366,
      height: 768,
      deviceScaleFactor: 1,
      mobile: false
    });

    const shot = await send('Page.captureScreenshot', { format: 'png' });
    const dest = path.join(outDir, 'links_1366_delete_drawer_open.png');
    fs.writeFileSync(dest, Buffer.from(shot.data, 'base64'));
    console.log('Saved delete drawer screenshot');

    ws.close();
  } catch (err) {
    console.error('Error during testDelete:', err);
  } finally {
    edge.kill();
  }
}

testDelete();
