const vm = require('vm');
const fs = require('fs');
const path = require('path');

const storeCode = fs.readFileSync(path.join(__dirname, '..', 'assets', 'js', 'store.js'), 'utf8');
const pagesCode = fs.readFileSync(path.join(__dirname, '..', 'assets', 'js', 'pages.js'), 'utf8');

const ctx = {
  console,
  URL,
  location: { hash: '#/links', pathname: '/', origin: 'http://localhost:8080' },
  localStorage: { getItem: () => null, setItem: () => {}, removeItem: () => {} }
};
ctx.window = ctx;
ctx.globalThis = ctx;
vm.createContext(ctx);

vm.runInContext(storeCode, ctx);
vm.runInContext(pagesCode, ctx);

const rendered = ctx.Pages.render('links');
console.log('Contains onboarding banner:', rendered.includes('Welcome to Linkey! Quickstart Guide'));
console.log('Contains open-onboarding-modal button:', rendered.includes('open-onboarding-modal'));
