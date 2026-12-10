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

console.log("=== Testing real user session transition ===");
// Initial state might have an existing profile loaded from storage
S.reset();
// Suppose user previously had some profile with title or something
console.log("1. S.state.profile before set-theme:", S.state.profile);

// User clicks a theme:
S.setTheme("dark_ember");
console.log("2. S.state.profile after setTheme('dark_ember'):", S.state.profile);
console.log("3. isThemeModified():", S.isThemeModified());

// What if the user had some remaining keys in profile before?
// Let's test with various leftover keys:
S.state.profile.title = "vinaysuthar";
S.state.profile.bio = "Hello everyone";
console.log("4. With title & bio, isThemeModified():", S.isThemeModified());
