const { chromium } = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://' + process.cwd() + '/' + (process.argv[3] || 'thumb.html')); await p.evaluate(() => document.fonts.ready);
await p.locator('#c').screenshot({path: process.argv[2] || 'out/thumb.png'}); await b.close(); })();
