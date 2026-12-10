
const { JSDOM } = require('jsdom');
const dom = new JSDOM('<!DOCTYPE html><html><body><div id="app"></div></body></html>', {
  url: 'http://localhost:5200/#/links'
});
global.window = dom.window;
global.document = dom.window.document;
global.location = dom.window.location;
global.localStorage = dom.window.localStorage;

require('./assets/js/store.js');
console.log('Store loaded. Current profile theme:', S.state.profile ? S.state.profile.theme : 'none');
console.log('Current theme():', S.theme().name, S.theme().bg);
