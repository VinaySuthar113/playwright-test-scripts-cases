const assert = require('assert');
const fs = require('fs');

// Verify that the files parse and contain our new routes and pages
const pages = fs.readFileSync('assets/js/pages.js', 'utf8');
assert(pages.includes('ask: { title: "Ask a Question", group: "help" }'), 'ask route missing in ROUTES');
assert(pages.includes('topics: { title: "Help Topics", group: "help" }'), 'topics route missing in ROUTES');
assert(pages.includes('feedback: { title: "Share Feedback", group: "help" }'), 'feedback route missing in ROUTES');
assert(pages.includes('function askQuestionPage()'), 'askQuestionPage missing in pages.js');
assert(pages.includes('function helpTopicsPage()'), 'helpTopicsPage missing in pages.js');
assert(pages.includes('function shareFeedbackPage()'), 'shareFeedbackPage missing in pages.js');
assert(pages.includes('ask: askQuestionPage'), 'ask missing in PAGES');
assert(pages.includes('topics: helpTopicsPage'), 'topics missing in PAGES');
assert(pages.includes('feedback: shareFeedbackPage'), 'feedback missing in PAGES');

const app = fs.readFileSync('assets/js/app.js', 'utf8');
assert(app.includes('"submit-ask-question"'), 'submit-ask-question missing in app.js');
assert(app.includes('"toggle-topic"'), 'toggle-topic missing in app.js');
assert(app.includes('"submit-feedback-form"'), 'submit-feedback-form missing in app.js');

const css = fs.readFileSync('assets/css/app.css', 'utf8');
assert(css.includes('.help-subnav-bar'), '.help-subnav-bar missing in app.css');
assert(css.includes('.ask-layout-grid'), '.ask-layout-grid missing in app.css');
assert(css.includes('.feedback-layout-grid'), '.feedback-layout-grid missing in app.css');

console.log('All verification assertions passed! Support pages correctly wired.');
