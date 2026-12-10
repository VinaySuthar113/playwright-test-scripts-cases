// Browser mockup
global.window = {
  localStorage: {
    getItem: () => null,
    setItem: () => {},
    removeItem: () => {}
  },
  location: {
    hash: '#/links',
    origin: 'http://localhost:5200',
    pathname: '/'
  }
};
global.localStorage = global.window.localStorage;
global.location = global.window.location;
global.document = {
  addEventListener: () => {},
  documentElement: { style: {} }
};

require('../assets/js/store.js');
console.log('Store loaded successfully.');
console.log('Initial profile theme:', S.state.profile ? S.state.profile.theme : 'none');
console.log('S.theme():', S.theme().name);
console.log('S.theme().bg:', S.theme().bg);
console.log('S.theme().btn:', S.theme().btn);
console.log('S.theme().fg:', S.theme().fg);
console.log('S.theme().btnFg:', S.theme().btnFg);
console.log('S.state.profile:', S.state.profile);
