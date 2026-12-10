const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawn } = require('child_process');

async function main() {
  const edgePath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe';
  const tmpUser = fs.mkdtempSync(path.join(os.tmpdir(), 'edge-cdp-'));
  const port = 9333;

  console.log(`Using temp profile: ${tmpUser} on port ${port}`);

  const edge = spawn(edgePath, [
    '--headless=new',
    '--disable-gpu',
    `--remote-debugging-port=${port}`,
    `--user-data-dir=${tmpUser}`,
    '--no-first-run',
    '--no-default-browser-check',
    '--hide-scrollbars',
    '--window-size=1440,1024',
    'about:blank'
  ]);

  try {
    let tabs = null;
    for (let i = 0; i < 20; i++) {
      try {
        const res = await fetch(`http://127.0.0.1:${port}/json`);
        tabs = await res.json();
        if (tabs && tabs.length) {
          console.log("Connected to Edge CDP!");
          break;
        }
      } catch (e) {
        await new Promise(r => setTimeout(r, 400));
      }
    }
    if (!tabs || !tabs.length) throw new Error("Could not connect");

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

    await send('Runtime.enable');
    await send('Page.enable');

    async function setViewport(w, h) {
      await send('Emulation.setDeviceMetricsOverride', {
        width: w,
        height: h,
        deviceScaleFactor: 1,
        mobile: false
      });
    }

    async function evalCode(expr) {
      await send('Runtime.evaluate', { expression: expr });
      await new Promise(r => setTimeout(r, 400));
    }

    const outDir = 'C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\captures_cust';
    fs.mkdirSync(outDir, { recursive: true });

    async function capture(fn) {
      const snap = await send('Page.captureScreenshot', { format: 'png' });
      fs.writeFileSync(path.join(outDir, fn), Buffer.from(snap.data, 'base64'));
      console.log(`Captured ${fn}`);
    }

    // 1. Test 1366x768 (User's Laptop)
    await setViewport(1366, 768);
    await send('Page.navigate', { url: 'http://127.0.0.1:5200/#/customize' });
    await new Promise(r => setTimeout(r, 2000));

    // Sign in state setup
    await evalCode(`
      Store.state.auth.signedIn = true;
      Store.state.auth.onboarded = true;
      Store.state.user.name = "Username_01";
      Store.state.user.handle = "username_01";
      Store.state.ui.customizeTab = "theme";
      Store.state.ui.themeSubtab = "customizable";
      Store.state.ui.showSaveModal = false;
      Store.state.ui.previewDevice = "phone";
      location.hash = "#/customize";
    `);
    await new Promise(r => setTimeout(r, 600));

    // Screen 1: Design_1 (Theme: Customizable) at 1366x768
    await capture('cust_1366_design1_customizable.png');

    // Screen 2: Design_2 (Theme: Curated) at 1366x768
    await evalCode(`
      Store.state.ui.themeSubtab = "curated";
      document.querySelector('[data-action="set-theme-subtab"][data-subtab="curated"]').click();
    `);
    await capture('cust_1366_design2_curated.png');

    // Screen 3: Design_3 (Header) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="header"]').click();
    `);
    await capture('cust_1366_design3_header.png');

    // Screen 4: Design_4 (Wallpaper) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="wallpaper"]').click();
    `);
    await capture('cust_1366_design4_wallpaper.png');

    // Screen 5: Design_5 (Text) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="text"]').click();
    `);
    await capture('cust_1366_design5_text.png');

    // Screen 6: Design_6 (Buttons) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="buttons"]').click();
    `);
    await capture('cust_1366_design6_buttons.png');

    // Screen 7: Design_7 (Colors) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="colors"]').click();
    `);
    await capture('cust_1366_design7_colors.png');

    // Screen 8: Design_8 (Footer) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="set-customize-tab"][data-tab="footer"]').click();
    `);
    await capture('cust_1366_design8_footer.png');

    // Screen 9: Design_9 (Save Changes Modal Dialog) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="open-save-modal"]').click();
    `);
    await capture('cust_1366_design9_save_modal.png');

    // Screen 10: Design_PC_Layout_1 (Theme on Desktop preview) at 1366x768
    await evalCode(`
      document.querySelector('[data-action="close-save-modal"]').click();
      document.querySelector('[data-action="set-customize-tab"][data-tab="theme"]').click();
      document.querySelector('[data-action="set-preview-device"][data-device="desktop"]').click();
    `);
    await capture('cust_1366_pc_layout_1.png');

    // Screen 11: 1440x1024 Desktop Figma baseline
    await setViewport(1440, 1024);
    await evalCode(`
      document.querySelector('[data-action="set-preview-device"][data-device="phone"]').click();
    `);
    await capture('cust_1440_design1.png');

    // Screen 12: 1024x768 Tablet
    await setViewport(1024, 768);
    await capture('cust_1024_tablet.png');

    ws.close();
    console.log("All captures completed successfully!");
  } finally {
    edge.kill();
    try { fs.rmSync(tmpUser, { recursive: true, force: true }); } catch (e) {}
  }
}

main().catch(console.error);
