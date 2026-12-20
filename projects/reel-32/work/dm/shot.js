// render dm.html to PNGs at 3x (1170x2532): dm_a.png (their messages) and dm_b.png (with his reply)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  for (const [q, f] of [['', 'dm_a.png'], ['?reply=1', 'dm_b.png']]) {
    await p.goto('file://' + __dirname + '/dm.html' + q); await p.waitForTimeout(300); await p.screenshot({ path: __dirname + '/' + f });
  }
  await b.close();
})();
