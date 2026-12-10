const vm = require('vm');
const fs = require('fs');

const code = fs.readFileSync('assets/js/store.js', 'utf8');
const sandbox = { 
  window: {}, 
  localStorage: { getItem: () => null, setItem: () => {} },
  URL: URL
};
sandbox.window = sandbox;
vm.createContext(sandbox);
vm.runInContext(code, sandbox);

const Store = sandbox.Store || sandbox.window.Store;

const gum = Store.extractProductMetadata('https://vinaysuthar.gumroad.com/l/minimal-portfolio-template');
console.log('Gumroad with URL global passed in:', gum);
