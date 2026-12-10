const fs = require('fs');
const path = require('path');
const vm = require('vm');

const baseDir = r = "C:\\Users\\Vinay Suthar\\OneDrive\\Documents\\Default Project\\linkey";
const mockStorage = {};
const ctx = vm.createContext({
  window: {},
  document: {
    addEventListener: () => {},
    getElementById: () => null,
    querySelector: () => null,
    querySelectorAll: () => []
  },
  localStorage: {
    getItem: (k) => mockStorage[k] || null,
    setItem: (k, v) => { mockStorage[k] = v; },
    removeItem: (k) => { delete mockStorage[k]; }
  },
  console,
  location: { hash: '#/customize' },
  navigator: { userAgent: 'node' }
});
ctx.window = ctx;
ctx.global = ctx;

try {
  vm.runInContext(fs.readFileSync(path.join(baseDir, 'assets/js/icons.js'), 'utf8'), ctx);
  vm.runInContext(fs.readFileSync(path.join(baseDir, 'assets/js/store.js'), 'utf8'), ctx);
  vm.runInContext(fs.readFileSync(path.join(baseDir, 'assets/js/pages.js'), 'utf8'), ctx);

  const html = ctx.Pages.render('customize');
  console.log('Render customize SUCCESS! Length:', html.length);
} catch (e) {
  console.error('Error rendering customize:', e);
}
