const {chromium} = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 390, height: 844}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto('file:///home/user/interview/ag-preguntas-web/index.html'); await p.screenshot({path:'q0.png',fullPage:true});
  const click=id=>p.evaluate(i=>document.getElementById(i).click(),id);
  const heads=[];
  for(let i=0;i<12;i++){ await click('next'); await p.waitForTimeout(150); heads.push(await p.evaluate(()=>(document.querySelector('main h1,main h2')||{}).textContent)); if(i==5) await p.screenshot({path:'q6.png',fullPage:true}); }
  console.log(heads.join(' | ')); await p.screenshot({path:'qend.png',fullPage:true});
  console.log(await p.evaluate(()=>[...document.querySelectorAll('button')].map(b=>b.id+':'+b.textContent.trim()).join(' | ')));
  console.log((await p.evaluate(()=>buildPrompt())).slice(0,900));
  await b.close(); console.log('errors',errs); })();
