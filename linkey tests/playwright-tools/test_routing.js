const fs = require('fs');
const content = fs.readFileSync('assets/js/store.js', 'utf8');

const p = content.indexOf('links: [');
const pEnd = content.indexOf('adminUsers:', p);
const linksCode = 'const uid = x => x;\n' + content.slice(p, pEnd).trim().replace(/,$/, ';');

const code = `
${linksCode}
function aiRouteLinks(list) {
  const pool = list.slice();
  const slots = [null, null, null, null, null, null, null];
  const thumbIdx = pool.findIndex(l => !!l.thumbnail);
  if (thumbIdx !== -1) slots[0] = pool.splice(thumbIdx, 1)[0];
  let bestHeroIdx = 0, bestHeroScore = -1;
  for (let i = 0; i < pool.length; i++) {
    let score = Number(pool[i].clicks || 0);
    if (score > bestHeroScore) { bestHeroScore = score; bestHeroIdx = i; }
  }
  slots[1] = pool.splice(bestHeroIdx, 1)[0];
  slots[2] = pool.shift();
  slots[3] = pool.shift();
  return slots;
}
const routed = aiRouteLinks(links);
routed.forEach((l, i) => console.log('Slot ' + i + ': ' + (l ? l.title : 'null')));
`;

fs.writeFileSync('tools/test_routing_output.js', code, 'utf8');
