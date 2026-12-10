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

console.log("=== Testing all themes isThemeModified after setTheme ===");

const themes = Object.keys(S.THEMES);
for (const themeKey of themes) {
  S.reset();
  S.setTheme(themeKey);
  const modified = S.isThemeModified();
  if (modified) {
    console.log("THEME MODIFIED IMMEDIATELY:", themeKey);
    // Find what made it modified
    const curThemeObj = S.THEMES[themeKey] || {};
    const s = S.state.profile.style || {};
    for (const k in s) {
      if (curThemeObj[k] !== undefined) {
        if (String(curThemeObj[k]).trim() !== String(s[k]).trim()) {
          console.log(`  Difference in style[${k}]: theme=${curThemeObj[k]} vs style=${s[k]}`);
        }
      } else {
        console.log(`  Key in style not in theme: style[${k}]=${s[k]}`);
      }
    }
  }
}
console.log("Done checking all canonical themes.");
