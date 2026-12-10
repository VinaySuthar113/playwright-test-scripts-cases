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

console.log("=== Testing hasCustomChanges flag vs isThemeModified ===");
S.reset();
S.setTheme("dark_ember");
if (!S.state.ui) S.state.ui = {};
S.state.ui.hasCustomChanges = false;

console.log("hasCustomChanges:", S.state.ui.hasCustomChanges);
console.log("isThemeModified():", S.isThemeModified());
