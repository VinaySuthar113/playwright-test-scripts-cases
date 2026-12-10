const assert = require("assert");
const fs = require("fs");
const path = require("path");

// Mock browser globals needed by store.js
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

console.log("--- Testing isThemeModified and saveCustomTheme duplication check ---");

// Test 1: Initially fresh profile with default bubblegum theme should NOT be modified
S.reset();
assert.strictEqual(S.isThemeModified(), false, "Fresh profile should not be marked as modified");

// Test 2: Selecting an existing theme (e.g. hadalpelagic) should NOT mark it as modified
S.setTheme("hadalpelagic");
assert.strictEqual(S.isThemeModified(), false, "Selecting existing theme should not mark it as modified");

// Test 3: Setting a style property (e.g. custom bgHex or btnStyle) should mark it as modified
S.setStyle({ bgHex: "#112233" });
assert.strictEqual(S.isThemeModified(), true, "Setting custom bgHex should mark theme as modified");

// Test 4: Reset style should revert modified state
S.resetStyle();
assert.strictEqual(S.isThemeModified(), false, "Reset style should revert modified state");

// Test 5: Custom style modification
S.setStyle({ btnStyle: "outline" });
assert.strictEqual(S.isThemeModified(), true, "Setting custom btnStyle should mark theme as modified");

// Test 6: saveCustomTheme duplicate validation when name is identical to existing canonical theme
const dupCanonical = S.saveCustomTheme("Bubblegum");
assert.strictEqual(dupCanonical.ok, false, "Saving with existing theme name Bubblegum should fail");
assert.ok(dupCanonical.error.includes("already exists in the database"), "Error message should mention already exists in the database");

// Test 7: saveCustomTheme duplicate validation when name is identical to current base theme
const dupHadal = S.saveCustomTheme("hadalpelagic");
assert.strictEqual(dupHadal.ok, false, "Saving with existing theme name hadalpelagic should fail");

// Test 8: Saving with a new name should succeed
const validNew = S.saveCustomTheme("Hadalpelagic Neon Special");
assert.strictEqual(validNew.ok, true, "Saving with a new unique name should succeed");

// Test 9: Saving again with that same new name should fail
const dupCustom = S.saveCustomTheme("Hadalpelagic Neon Special");
assert.strictEqual(dupCustom.ok, false, "Saving again with duplicate custom name should fail");
assert.ok(dupCustom.error.includes("already exists in the database"), "Error message should mention already exists in the database");

console.log("All theme modification & save validation tests passed successfully!");
