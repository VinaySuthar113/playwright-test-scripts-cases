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

console.log("=== Testing real user state with existing profile ===");

// Suppose user already has customized profile from before:
S.state.profile = {
  theme: "bubblegum",
  wallpaperType: "gradient",
  bgHex: "#ff0000",
  btnStyle: "shadow",
  style: {
    bg: "gradient",
    gradient: "sunset"
  }
};

console.log("1. Prior profile has customizations. isThemeModified():", S.isThemeModified()); // true

// User clicks on Dark Ember:
S.setTheme("dark_ember");

console.log("2. After S.setTheme('dark_ember'), profile is:", S.state.profile);
console.log("3. isThemeModified():", S.isThemeModified());
