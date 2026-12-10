const fs = require("fs");
const path = require("path");
const vm = require("vm");
const { ok } = require("assert");

const ROOT = path.resolve(__dirname, "..");

const sandbox = {
  console,
  document: { createElement: () => ({ style: {}, appendChild() {}, setAttribute() {} }), addEventListener() {}, removeEventListener() {} },
  setTimeout,
  URL,
  URLSearchParams,
  LINKEY_CONFIG: {
    supabaseUrl: "https://demo.supabase.co",
    supabaseAnonKey: "anon-key"
  },
  location: {
    origin: "http://localhost:5200",
    pathname: "/",
    search: "",
    hash: ""
  },
  localStorage: {
    _data: {},
    getItem(k) { return this._data[k] || null; },
    setItem(k, v) { this._data[k] = String(v); },
    removeItem(k) { delete this._data[k]; }
  }
};
sandbox.window = sandbox;
sandbox.globalThis = sandbox;
vm.createContext(sandbox);

vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/store.js"), "utf8"), sandbox, { filename: "store.js" });
vm.runInContext(fs.readFileSync(path.join(ROOT, "assets/js/cloud.js"), "utf8"), sandbox, { filename: "cloud.js" });

const Store = sandbox.Store;
const Cloud = sandbox.Cloud;

console.log("--- 1. Testing IDOR Protection ---");
const link1 = Store.addLink({ title: "My Test Link", url: "https://example.com" });
ok(link1 && link1.id, "Link created with id");
ok(link1.userId, "Link has owner userId");

// Attempt mutation by spoofed user
link1.userId = "different_user";
Store.updateLink(link1.id, { title: "Hacked Title" });
const checkL = Store.state.links.find(l => l.id === link1.id);
ok(checkL.title === "My Test Link", "IDOR blocked on updateLink");

Store.deleteLink(link1.id);
const checkL2 = Store.state.links.find(l => l.id === link1.id);
ok(checkL2, "IDOR blocked on deleteLink");

Store.toggleLink(link1.id);
const checkL3 = Store.state.links.find(l => l.id === link1.id);
ok(checkL3.active === true, "IDOR blocked on toggleLink");

// Legitimate owner mutation
link1.userId = (Store.state.auth && Store.state.auth.userId) || "usr_owner";
Store.updateLink(link1.id, { title: "Legit Updated Title" });
ok(Store.state.links.find(l => l.id === link1.id).title === "Legit Updated Title", "Legitimate owner update permitted");

console.log("--- 2. Testing Mutation Rate Limiting ---");
for (let i = 0; i < 40; i++) {
  Store.addLink({ title: `Spam Link ${i}`, url: "https://example.com" });
}
ok(Store.state.links.length <= 35, "Link addition rate limiter engaged");

for (let i = 0; i < 40; i++) {
  Store.addProduct({ name: `Spam Product ${i}`, price: 10 });
}
ok(Store.state.products.length <= 35, "Product addition rate limiter engaged");

console.log("--- 3. Testing Enhanced safeUrl Validation ---");
ok(Store.safeUrl("https://user:password@evil.com/phish") === "#", "Embedded credentials blocked");
ok(Store.safeUrl("https://evil.com/\x00evil") === "#", "Control characters blocked");
ok(Store.safeUrl("https://good.com/path") === "https://good.com/path", "Legitimate URL permitted");

console.log("--- 4. Testing OAuth CSRF State in Cloud ---");
const parsed = Cloud.parseRedirect("?code=testcode123&state=state_secret_123", "");
ok(parsed.state === "state_secret_123", "Redirect parsed state correctly");


console.log("--- 5. Testing Access Token Tamper Detection in Cloud ---");
Cloud.saveSession({ access_token: "valid_token_xyz", expires_in: 3600 });
ok(Cloud.session() && Cloud.session().access_token === "valid_token_xyz", "Session stored and hash matches");

// Simulate an attacker tampering with localStorage access_token directly
const raw = JSON.parse(sandbox.localStorage.getItem("linkey.cloud.v1"));
raw.access_token = "tampered_token_abc";
sandbox.localStorage.setItem("linkey.cloud.v1", JSON.stringify(raw));

ok(Cloud.session() === null, "Tampered token rejected by session() tamper-check");
console.log("Tamper check verified successfully");

console.log("--- ALL SECURITY REGRESSION TESTS PASSED GREEN ---");
