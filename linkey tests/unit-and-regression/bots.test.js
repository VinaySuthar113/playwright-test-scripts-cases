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

// Load Store mock
require(path.join(__dirname, "../assets/js/store.js"));
// Load BotEngine
require(path.join(__dirname, "../assets/js/bots.js"));

const BE = global.BotEngine;
console.log("=== Testing BotEngine Autonomous User System ===");

// 1. Verify personas loaded
const personas = BE.getPersonas();
assert.strictEqual(personas.length, 4, "Should have 4 personas");
console.log("Personas loaded:", personas.map(p => p.name).join(", "));

// Persona immutability test
personas[0].name = "Mutated Name";
assert.notStrictEqual(BE.getPersonas()[0].name, "Mutated Name", "Personas array must be defensively cloned");

// 2. Initial telemetry state
let tel = BE.getTelemetry();
assert.strictEqual(typeof tel.monetizationScore, "number", "Should have monetizationScore");
assert.strictEqual(typeof tel.uxHealthScore, "number", "Should have uxHealthScore");

// 3. Test running instant batch simulations
BE.runBatch(5);
tel = BE.getTelemetry();
assert.strictEqual(tel.sessionsCount, 5, "Should have completed 5 simulated sessions");
assert.ok(tel.recentEvents.length > 0, "Should have generated live stream events");
console.log("5 sessions completed. Recent event:", tel.recentEvents[0]);

// 4. Test issue detection & resolution
BE.addIssue("high", "Broken Target", "Test target URL is unreachable");
tel = BE.getTelemetry();
const openIssues = tel.detectedIssues.filter(i => !i.fixed);
assert.ok(openIssues.length > 0, "Should have an open issue");
const issueId = openIssues[0].id;

const healthBefore = tel.uxHealthScore;
BE.resolveIssue(issueId);
tel = BE.getTelemetry();
const resolved = tel.detectedIssues.find(i => i.id === issueId);
assert.strictEqual(resolved.fixed, true, "Issue should be marked resolved");
assert.ok(tel.uxHealthScore >= healthBefore, "UX health should recover after resolving issue");

// 5. Test URL validator
assert.strictEqual(BE.isValidUrl("https://example.com"), true, "https URL should be valid");
assert.strictEqual(BE.isValidUrl("http://example.com"), true, "http URL should be valid");
assert.strictEqual(BE.isValidUrl("mailto:test@example.com"), true, "mailto URL should be valid");
assert.strictEqual(BE.isValidUrl("tel:+123456789"), true, "tel URL should be valid");
assert.strictEqual(BE.isValidUrl("/portfolio"), true, "relative path should be valid");
assert.strictEqual(BE.isValidUrl("#"), false, "hash only is not a valid destination");
assert.strictEqual(BE.isValidUrl(""), false, "empty URL is invalid");
assert.strictEqual(BE.isValidUrl(null), false, "null URL is invalid");

// 6. Test AI Profile Doctor diagnostic
const diag = BE.diagnoseProfile();
assert.ok(diag.score >= 0 && diag.score <= 100, "Diagnostic score should be bounded 0-100");
assert.ok(typeof diag.grade === "string", "Diagnostic grade should be a string");
assert.ok(Array.isArray(diag.suggestions), "Diagnostic suggestions should be an array");
console.log("AI Doctor Diagnostic Score:", diag.score, "(" + diag.grade + ") with", diag.suggestions.length, "suggestions");

// 7. Test 1-click apply suggestion fix
if (diag.suggestions.length > 0) {
  const firstSug = diag.suggestions[0];
  const applied = BE.applySuggestionFix(firstSug.actionKey, firstSug.data);
  assert.strictEqual(applied, true, "1-click suggestion fix should execute successfully");
}

// 8. Test clear telemetry
BE.clear();
tel = BE.getTelemetry();
assert.strictEqual(tel.sessionsCount, 0, "Session count should be reset");
assert.strictEqual(tel.recentEvents.length, 0, "Recent events should be empty");
assert.strictEqual(tel.detectedIssues.length, 0, "Issues should be cleared");
assert.strictEqual(tel.uxHealthScore, 98.0, "Health score should reset cleanly");

// 9. Test toggle start/stop
const started = BE.toggle();
assert.strictEqual(started, true, "Should be running after toggle");
const stopped = BE.toggle();
assert.strictEqual(stopped, false, "Should be stopped after second toggle");

console.log("All BotEngine tests passed successfully!");
