import { createRequire } from 'module'; const { chromium } = createRequire(process.env.NODE_PATH+'/x.js')('playwright'); import fs from 'fs';
const D='/tmp/claude-0/s/688165551836/scratchpad/d73', FONT='file:///tmp/claude-0/s/688165551836/scratchpad/fonts/x/fontsource-saira-extra-condensed-5.3.1/package/files/saira-extra-condensed-latin-500-normal.woff2', fs0=63.68;
const lines=[['Day 73 of Bulk',1],['Belt squat',1],['270kg x 5',1],['(Day 63: 260kg x 5)',0.9]];
const html=`<style>@font-face{font-family:S;src:url('${FONT}');font-weight:500}
 html,body{margin:0;width:1080px;height:1920px;background:transparent;position:relative;overflow:hidden}
 img{position:absolute;left:80px;top:134px;width:424px}
 .t{position:absolute;left:0;right:0;top:818px;text-align:center;font-family:S;font-weight:500;color:#fff;-webkit-text-stroke:7px #E0161B;paint-order:stroke fill;line-height:1}
 .l{display:block;margin-bottom:var(--g)}</style><img src="file://${D}/panel.jpg"><div class=t>${lines.map(([s,z])=>`<span class=l style="font-size:${(fs0*z).toFixed(1)}px;--g:${(fs0*0.52*z).toFixed(1)}px">${s}</span>`).join('')}</div>`;
fs.writeFileSync(D+'/ovf.html',html);
const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1080,height:1920}}); await p.goto('file://'+D+'/ovf.html'); await p.evaluate(()=>document.fonts.ready); await p.waitForTimeout(150);
await p.screenshot({path:D+'/overlay_final.png',omitBackground:true}); await b.close();
