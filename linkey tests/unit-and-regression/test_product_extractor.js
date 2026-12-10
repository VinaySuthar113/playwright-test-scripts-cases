const vm = require('vm');
const fs = require('fs');
const assert = require('assert');

const code = fs.readFileSync('assets/js/store.js', 'utf8');
const sandbox = { window: {}, localStorage: { getItem: () => null, setItem: () => {} } };
sandbox.window = sandbox;
vm.createContext(sandbox);
vm.runInContext(code, sandbox);

const Store = sandbox.Store || sandbox.window.Store;
console.log('Testing Store.extractProductMetadata in browser-like environment...');

// 1. Gumroad
const gum = Store.extractProductMetadata('https://vinaysuthar.gumroad.com/l/minimal-portfolio-template');
console.log('Gumroad:', gum);
assert.strictEqual(gum.subtitle, 'Gumroad');
assert.strictEqual(gum.title, 'Minimal Portfolio Template');
assert.strictEqual(gum.type, 'Digital');

// 2. Etsy
const etsy = Store.extractProductMetadata('https://www.etsy.com/listing/1429581942/vintage-ceramic-coffee-mug');
console.log('Etsy:', etsy);
assert.strictEqual(etsy.subtitle, 'Etsy');
assert.strictEqual(etsy.title, 'Vintage Ceramic Coffee Mug');
assert.strictEqual(etsy.type, 'Physical');

// 3. Shopify
const shopify = Store.extractProductMetadata('https://gymshark.com/products/seamless-workout-hoodie');
console.log('Shopify:', shopify);
assert.strictEqual(shopify.subtitle, 'Gymshark');
assert.strictEqual(shopify.title, 'Seamless Workout Hoodie');
assert.strictEqual(shopify.type, 'Physical');

// 4. Notion
const notion = Store.extractProductMetadata('https://vinay.notion.site/second-brain-productivity-system');
console.log('Notion:', notion);
assert.strictEqual(notion.subtitle, 'Notion Template');
assert.strictEqual(notion.title, 'Second Brain Productivity System');
assert.strictEqual(notion.type, 'Digital');

console.log('All product extraction tests PASSED successfully!');
