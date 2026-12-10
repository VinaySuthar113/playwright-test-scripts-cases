const path = require("path");

global.window = global;
global.localStorage = {
  _data: {},
  getItem(k) { return this._data[k] !== undefined ? this._data[k] : null; },
  setItem(k, v) { this._data[k] = String(v); },
  removeItem(k) { delete this._data[k]; },
  clear() { this._data = {}; }
};
global.location = { pathname: "/", search: "", hash: "" };
global.history = { pushState() {}, replaceState() {} };

const storePath = path.join(__dirname, "../assets/js/store.js");
require(storePath);
const S = global.Store;

console.log("=== Debugging Dark Ember isThemeModified ===");

S.reset();
console.log("Initial profile:", JSON.stringify(S.state.profile, null, 2));

S.setTheme("dark_ember");
console.log("After setTheme('dark_ember'):");
console.log("profile:", JSON.stringify(S.state.profile, null, 2));
console.log("isThemeModified():", S.isThemeModified());
