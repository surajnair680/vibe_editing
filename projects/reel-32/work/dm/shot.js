// render dm.html at 3x: dm_a.png / dm_b.png (full screen) and bubbles_a.png / bubbles_b.png (just the bubbles,
// cropped from the real element positions with 16 px padding; his note: no upper part)
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 3 });
  for (const [q, k] of [['?n=1', '1'], ['?n=2', 'a'], ['?n=3', 'b'], ['?n=1&narrow', 'n1'], ['?n=2&narrow', 'n2']]) {
    await p.goto('file://' + __dirname + '/dm.html' + q); await p.waitForTimeout(300);
    if (k[0] !== 'n') await p.screenshot({ path: `${__dirname}/dm_${k}.png` });
    const box = await p.evaluate(() => {
      document.querySelectorAll('.stamp, .input, .home').forEach(e => e.style.visibility = 'hidden');
      const els = [...document.querySelectorAll('.row, .seen')].filter(e => getComputedStyle(e).visibility !== 'hidden' && e.textContent.trim());
      const r = els.map(e => e.getBoundingClientRect());
      return { y0: Math.min(...r.map(x => x.top)), y1: Math.max(...r.map(x => x.bottom)) };
    });
    const pad = 16;
    await p.screenshot({ path: `${__dirname}/bubbles_${k}.png`, clip: { x: 0, y: box.y0 - pad, width: k[0] === 'n' ? 224 : 390, height: box.y1 - box.y0 + 2 * pad } });
  }
  await b.close();
})();
