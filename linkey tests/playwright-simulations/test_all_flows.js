const fs = require('fs');
const { spawn } = require('child_process');

async function capture() {
  const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  const userData = 'C:\\Users\\Vinay Suthar\\.gemini\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\cdp_test';
  const scratch = 'C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch';

  const edge = spawn(edgePath, [
    '--headless=new',
    '--disable-gpu',
    '--remote-debugging-port=9222',
    `--user-data-dir=${userData}`,
    '--hide-scrollbars',
    '--window-size=1440,1024',
    'about:blank'
  ]);

  try {
    await new Promise(r => setTimeout(r, 1200));
    const res = await fetch('http://127.0.0.1:9222/json');
    const tabs = await res.json();
    const pageTab = tabs.find(t => t.type === 'page') || tabs[0];
    const ws = new WebSocket(pageTab.webSocketDebuggerUrl);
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

    // 1. Capture #/links
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/links' });
    await new Promise(r => setTimeout(r, 2000));
    
    // Set seed state matching Figma Home_1
    await send('Runtime.evaluate', {
      expression: `
        Store.state.auth.signedIn = true;
        Store.state.auth.onboarded = true;
        Store.state.user.name = "Username_01";
        Store.state.user.handle = "username_01";
        Store.state.profile.title = "Username_01";
        Store.state.profile.theme = "dark_ember";
        Store.state.ui = Store.state.ui || {};
        Store.state.ui.openDrawerId = null;
        Store.state.ui.inlineCollectionOpen = false;
        Store.commit();
        if (window.refresh) window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    let shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_links_home1.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_links_home1.png');

    // 2. Open card drawer (Home_2: account tab)
    await send('Runtime.evaluate', {
      expression: `
        Store.state.ui.openDrawerId = Store.state.links[0].id;
        Store.state.ui.drawerTab = "account";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_links_home2_drawer.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_links_home2_drawer.png');

    // 3. Switch drawer to layout tab (Home_3)
    await send('Runtime.evaluate', {
      expression: `
        Store.state.ui.drawerTab = "layout";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_links_home3_layout.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_links_home3_layout.png');

    // 4. Open inline collection creator (Home_6)
    await send('Runtime.evaluate', {
      expression: `
        Store.state.ui.openDrawerId = null;
        Store.state.ui.inlineCollectionOpen = true;
        Store.state.ui.collectionTitle = "Launches";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_links_home6_collection.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_links_home6_collection.png');

    // 5. Navigate to #/customize (Design_1: Customizable with Dark Ember)
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/customize' });
    await new Promise(r => setTimeout(r, 1000));
    await send('Runtime.evaluate', {
      expression: `
        Store.state.profile.theme = "dark_ember";
        Store.state.ui.customizeTab = "theme";
        Store.state.ui.themeSubtab = "customizable";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_design1_customizable.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_design1_customizable.png');

    // 6. Curated themes tab (Design_2: GameBoy)
    await send('Runtime.evaluate', {
      expression: `
        Store.state.ui.themeSubtab = "curated";
        Store.state.profile.theme = "gameboy";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_design2_curated.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_design2_curated.png');

    // 7. Header tab (Design_3)
    await send('Runtime.evaluate', {
      expression: `
        Store.state.ui.customizeTab = "header";
        window.refresh();
      `
    });
    await new Promise(r => setTimeout(r, 500));
    shot = await send('Page.captureScreenshot', { format: 'png' });
    fs.writeFileSync(`${scratch}\\capture_design3_header.png`, Buffer.from(shot.data, 'base64'));
    console.log('Saved capture_design3_header.png');

    ws.close();
  } finally {
    edge.kill();
  }
}

capture().catch(console.error);
