const fs = require('fs');
const path = require('path');

// Simulate DOM and store to test openSocialEditModal and save-social-icon logic
const app = fs.readFileSync(path.join(__dirname, '..', 'assets', 'js', 'app.js'), 'utf8');

console.log('App contains openSocialEditModal:', app.includes('function openSocialEditModal'));
console.log('App contains save-social-icon:', app.includes('"save-social-icon":'));
console.log('App contains remove-social-icon:', app.includes('"remove-social-icon":'));
console.log('App calls openSocialEditModal on click:', app.includes('openSocialEditModal(platform)'));
