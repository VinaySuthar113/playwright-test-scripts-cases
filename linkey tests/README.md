# Linkey Tests

Complete test suite and Playwright browser verification scripts for **Linkey** (`https://github.com/VinaySuthar113/linkey`).

## Structure

- **`unit-and-regression/`** (17 files) — Core Node unit/regression suites (`unit.test.js`, `bots.test.js`, `security_regression.test.js`, `theme_save_validation.test.js`, feature scenarios).
- **`playwright-tools/`** (97 files) — Playwright & DOM verification scripts from `linkey/tools/` plus `test_cases_roster.json`.
- **`playwright-simulations/`** (72 files) — Session Playwright verification scripts (mobile/desktop parity, hover motions, responsive controls, showcase pages, image speed, live checks).

## Running Core Unit Tests

From the main `linkey` repository root:

```bash
npm test
```

## Running Playwright Scripts (Python / Node)

Start a static server from the `linkey` repo root (`python -m http.server 8080`) or point the script at the live deployment, then run e.g.:

```bash
python "linkey tests/playwright-simulations/verify_mobile_hover.py"
python "linkey tests/playwright-simulations/verify_pc_icons.py"
```
