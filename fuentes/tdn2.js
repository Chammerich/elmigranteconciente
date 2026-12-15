const {chromium} = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 390, height: 844}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto('file:///home/user/interview/danny-personal-web/index.html');
  const click=id=>p.evaluate(i=>document.getElementById(i).click(),id);
  for(let i=0;i<13;i++){ await click('next'); await p.waitForTimeout(120); const h=await p.evaluate(()=>(document.querySelector('main h2')||{}).textContent+' '+document.getElementById('stepinfo').textContent); console.log(h); if(i==5) await p.screenshot({path:'dcol.png',fullPage:true}); }
  console.log('errors',errs);
  const q=await b.newPage({viewport:{width:390,height:844}}); await q.goto('file:///home/user/interview/danny-profesional-web/index.html'); console.log((await q.evaluate(()=>document.querySelector('main').innerText)).slice(0,400));
  await b.close(); })();
