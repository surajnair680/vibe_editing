// render every distinct state of the chat panel: work/hook/frames/chat_<frame>.png (30 fps, 0 to 6.833 s)
const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:726}});
await p.goto('file://'+__dirname+'/chat.html');await p.evaluate(()=>document.fonts.ready);await p.evaluate(()=>seek(0));await p.waitForTimeout(300);
const M=[1.47,3.05,5.0];for(let f=0;f<205;f++){const t=f/30;if(f&&!M.some(m=>t>m&&t<m+.34))continue;await p.evaluate(t=>seek(t),t);await p.screenshot({path:`${__dirname}/frames/chat_${String(f).padStart(3,'0')}.png`})}await b.close()})()
