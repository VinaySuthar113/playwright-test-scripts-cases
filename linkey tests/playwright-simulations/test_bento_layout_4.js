const fs = require("fs");
const path = require("path");
const vm = require("vm");

const root = "C:/Users/Vinay Suthar/OneDrive/Documents/Default Project/linkey";

const sandbox = {
  console,
  document: { createElement: () => ({ style: {}, appendChild() {}, setAttribute() {} }), addEventListener() {}, removeEventListener() {} },
  setTimeout,
  URL,
  URLSearchParams,
  localStorage: {
    getItem: () => null,
    setItem: () => {}
  }
};
sandbox.window = sandbox;
sandbox.globalThis = sandbox;

vm.createContext(sandbox);

for (const file of ["assets/js/icons.js", "assets/js/store.js", "assets/js/pages.js"]) {
  vm.runInContext(fs.readFileSync(path.join(root, file), "utf8"), sandbox, { filename: file });
}

const P = sandbox.Pages;
const S = sandbox.Store;

const links4 = [
  { id: "1", title: "L1", url: "https://example.com/1", active: true },
  { id: "2", title: "L2", url: "https://example.com/2", active: true },
  { id: "3", title: "L3", url: "https://example.com/3", active: true },
  { id: "4", title: "L4", url: "https://example.com/4", active: true }
];

const view = {
  name: "Vinay",
  handle: "vinaysuthar",
  links: links4,
  desktopLayout: "bento",
  theme: "dark_ember",
  style: { btnShape: "rounded", align: "center", avatar: "circle" }
};

const html = P.bioPage(view);
console.log("Has desktop-tablet-grid--viewer-4:", html.includes("desktop-tablet-grid--viewer-4"));
console.log("Matched grid class:", html.match(/desktop-tablet-grid[^\s"']*/g));
