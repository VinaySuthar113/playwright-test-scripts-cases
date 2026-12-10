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

console.log("=== Testing real default state & profile after setTheme ===");
S.reset();
console.log("Default profile:", S.state.profile);

// What happens if user had some fields created by freshSetup or user actions?
console.log("Checking all themes after setTheme:");
for (const themeKey of Object.keys(S.THEMES)) {
  S.reset();
  S.setTheme(themeKey);
  const mod = S.isThemeModified();
  if (mod) {
    console.log(`Theme ${themeKey} is considered MODIFIED!`);
  }
}

// Now test if user previously had titleFont, btnRadius, etc. in profile
S.reset();
S.state.profile.titleFont = "'Rubik', sans-serif";
S.state.profile.btnRadius = "12px";
console.log("Before setTheme, profile has titleFont, btnRadius. isThemeModified:", S.isThemeModified());

S.setTheme("dark_ember");
console.log("After setTheme('dark_ember'), isThemeModified:", S.isThemeModified());
console.log("Profile after setTheme:", S.state.profile);
