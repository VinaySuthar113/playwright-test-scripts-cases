const assert = require("assert");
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

console.log("=== Testing User Scenarios ===");

// SCENARIO 1:
// Choose bubblegum -> No changes done -> Save -> No new theme or name, just Save
console.log("--- Scenario 1 ---");
S.reset();
S.setTheme("bubblegum");
assert.strictEqual(S.isThemeModified(), false, "Bubblegum should not be modified");
// Save action logic:
const canDirectSave = !S.isThemeModified();
assert.strictEqual(canDirectSave, true, "Should directly save without modal");

// SCENARIO 2:
// Choose bubblegum -> Change font color -> save as new -> change name and save
console.log("--- Scenario 2 ---");
// Simulate user picking font color (fg) in Colors or Text tab:
S.state.profile.fg = "#FF0055";
S.setStyle({ fg: "#FF0055" });

assert.strictEqual(S.isThemeModified(), true, "Theme must now be detected as modified");

// User clicks save -> opens Save as new modal
const mustOpenModal = S.isThemeModified();
assert.strictEqual(mustOpenModal, true, "Must open Save as new modal");

// If user clicks save WITHOUT changing the name ("Bubblegum"):
const unchangedAttempt = S.saveCustomTheme("Bubblegum");
assert.strictEqual(unchangedAttempt.ok, false, "Saving without changing base theme name must fail");
assert.ok(unchangedAttempt.error.includes("already exists in the database"), "Must warn that theme already exists in database");

// If user changes name to "My Bubblegum Neon" and saves:
const changedAttempt = S.saveCustomTheme("My Bubblegum Neon");
assert.strictEqual(changedAttempt.ok, true, "Saving with changed name must succeed");
assert.strictEqual(changedAttempt.theme.name, "My Bubblegum Neon");
assert.strictEqual(changedAttempt.theme.style.fg, "#FF0055");

console.log("All scenarios tested and working exactly as expected!");
