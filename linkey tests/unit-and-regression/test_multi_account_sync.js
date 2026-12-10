const fs = require("fs");
const path = require("path");
const vm = require("vm");

const ROOT = path.resolve(__dirname, "..");

const storage = {};
const sandbox = {
  console,
  document: { createElement: () => ({ style: {}, appendChild() {}, setAttribute() {} }), addEventListener() {} },
  window: {},
  localStorage: {
    getItem: (k) => (k in storage ? storage[k] : null),
    setItem: (k, v) => { storage[k] = String(v); },
    removeItem: (k) => { delete storage[k]; },
    clear: () => { for (const k in storage) delete storage[k]; }
  },
  setTimeout: global.setTimeout,
  clearTimeout: global.clearTimeout,
  setInterval: global.setInterval,
  clearInterval: global.clearInterval,
  Date: global.Date
};
sandbox.window = sandbox;

function load(file) {
  const code = fs.readFileSync(path.join(ROOT, file), "utf8");
  vm.runInNewContext(code, sandbox, { filename: file });
}

load("assets/js/config.js");
load("assets/js/icons.js");
load("assets/js/store.js");

const S = sandbox.Store;
if (!S) throw new Error("Store failed to load in sandbox");

console.log("Testing Multi-Account Social Sync...");

// 1. Setup clean state with 2 Instagram links
S.state.links = [
  {
    id: "link_ig_main",
    title: "Main Instagram",
    url: "https://instagram.com/vinay__suthar24",
    platform: "instagram"
  },
  {
    id: "link_ig_photo",
    title: "Nature Photography",
    url: "https://instagram.com/the__nature113",
    platform: "instagram"
  }
];

// 2. Connect first Instagram account
const res1 = S.connectSocialAccount("instagram", "vinay__suthar24", {
  pfp: "https://cdn.example.com/vinay.jpg",
  posts: [
    { id: "post_1", title: "Vinay Post 1", thumbnail: "https://cdn.example.com/vinay_post1.jpg" }
  ]
}, "link_ig_main");

if (!res1.ok || res1.account.handle !== "vinay__suthar24") {
  throw new Error("Account 1 failed to connect properly");
}

// 3. Connect second Instagram account
const res2 = S.connectSocialAccount("instagram", "the__nature113", {
  pfp: "https://cdn.example.com/nature.jpg",
  posts: [
    { id: "post_2", title: "Nature Post 1", thumbnail: "https://cdn.example.com/nature_post1.jpg" }
  ]
}, "link_ig_photo");

if (!res2.ok || res2.account.handle !== "the__nature113") {
  throw new Error("Account 2 failed to connect properly");
}

// 4. Verify getConnectedSocial retrieves distinct accounts for each link
const conn1 = S.getConnectedSocial("instagram", "link_ig_main");
const conn2 = S.getConnectedSocial("instagram", "link_ig_photo");

if (!conn1 || conn1.handle !== "vinay__suthar24" || conn1.pfp !== "https://cdn.example.com/vinay.jpg") {
  throw new Error("Link 1 does not map to Vinay's account: " + JSON.stringify(conn1));
}

if (!conn2 || conn2.handle !== "the__nature113" || conn2.pfp !== "https://cdn.example.com/nature.jpg") {
  throw new Error("Link 2 does not map to Nature's account: " + JSON.stringify(conn2));
}

// 5. Verify effectiveThumbnail retrieves each account's respective thumbnail
const thumb1 = S.effectiveThumbnail(S.state.links[0]);
const thumb2 = S.effectiveThumbnail(S.state.links[1]);

console.log("Thumb 1:", thumb1);
console.log("Thumb 2:", thumb2);

if (thumb1 !== "https://cdn.example.com/vinay.jpg") {
  throw new Error("Expected thumb1 to be Vinay avatar, got: " + thumb1);
}
if (thumb2 !== "https://cdn.example.com/nature.jpg") {
  throw new Error("Expected thumb2 to be Nature avatar, got: " + thumb2);
}

// 6. Verify disconnect on Link 1 does not affect Link 2
S.disconnectSocialAccount("instagram", "link_ig_main");
const conn1After = S.getConnectedSocial("instagram", "link_ig_main");
const conn2After = S.getConnectedSocial("instagram", "link_ig_photo");

if (conn1After) {
  throw new Error("Link 1 should be disconnected");
}
if (!conn2After || conn2After.handle !== "the__nature113") {
  throw new Error("Link 2 should still remain connected to Nature");
}

console.log("ALL MULTI-ACCOUNT SOCIAL SYNC TESTS PASSED! 🚀");
