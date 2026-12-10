
const uid = x => x;
const links = [
        { id: uid("lnk"), kind: "social", platform: "instagram", title: "Instagram", url: "https://www.instagram.com/vinaysuthar", thumbnail: "https://images.unsplash.com/photo-1618005182384-a83a8bd57fbe?w=600&auto=format&fit=crop&q=80", active: true, clicks: 2310, views: 5400, note: "Visual design showcase" },
        { id: uid("lnk"), kind: "social", platform: "whatsapp", title: "WhatsApp", url: "https://wa.me/919920063740", active: true, clicks: 1420, views: 3200 },
        { id: uid("lnk"), kind: "link", title: "Portfolio", url: "https://designer-vinay-suthar.vercel.app", thumbnail: "https://designer-vinay-suthar.vercel.app/assets/images/linky/Linkey_Hero_Dashboard.png", active: true, clicks: 3105, views: 7800 },
        { id: uid("lnk"), kind: "social", platform: "youtube", title: "Showreel 2026", url: "https://youtube.com/@vinaysuthar", thumbnail: "https://images.unsplash.com/photo-1536240478700-b869070f9279?w=600&auto=format&fit=crop&q=80", active: true, clicks: 980, views: 2100 }
      ];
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
