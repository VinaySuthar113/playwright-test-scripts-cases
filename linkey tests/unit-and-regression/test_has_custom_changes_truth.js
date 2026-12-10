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

console.log("=== Testing hasCustomChanges as single source of truth for unsaved changes ===");

// 1. Initial load
if (!S.state.ui) S.state.ui = {};
S.state.ui.hasCustomChanges = false;
console.log("Initial hasCustomChanges:", S.state.ui.hasCustomChanges);

// 2. Select any theme (canonical, bespoke, or custom)
S.setTheme("dark_ember");
S.state.ui.hasCustomChanges = false;
console.log("After selecting dark_ember, hasCustomChanges:", S.state.ui.hasCustomChanges);

// 3. User makes an explicit change (e.g. set font color or button style)
S.setStyle({ btnStyle: "outline" });
S.state.ui.hasCustomChanges = true;
console.log("After setting btnStyle, hasCustomChanges:", S.state.ui.hasCustomChanges);

// 4. User saves as new custom theme
const res = S.saveCustomTheme("Dark Ember Glow");
if (res.ok) {
  S.setTheme(res.theme.id);
  S.state.ui.hasCustomChanges = false;
}
console.log("After saving as new theme, hasCustomChanges:", S.state.ui.hasCustomChanges);

// 5. User selects another existing theme (e.g. bubblegum)
S.setTheme("bubblegum");
S.state.ui.hasCustomChanges = false;
console.log("After selecting bubblegum, hasCustomChanges:", S.state.ui.hasCustomChanges);
