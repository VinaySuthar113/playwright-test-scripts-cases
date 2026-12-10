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

console.log("=== Testing isThemeModified logic edge cases ===");
S.reset();
console.log("1. Initial state:", S.state.profile);
console.log("   isThemeModified():", S.isThemeModified());

// What if state.profile.style has bg: "theme"?
console.log("2. style: { bg: 'theme' }, isThemeModified():", S.isThemeModified());

// What if user selects a custom theme?
const saved = S.saveCustomTheme("My Own Cool Theme");
console.log("3. Created custom theme:", saved.ok, saved.theme && saved.theme.id);
S.setTheme(saved.theme.id);
console.log("4. After setTheme(customThemeId):", S.state.profile);
console.log("   isThemeModified():", S.isThemeModified());
