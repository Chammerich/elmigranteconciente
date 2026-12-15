const {chromium} = require('playwright');
(async () => { const b = await chromium.launch();
 for(const n of ['danny-personal']){
  const p = await b.newPage({viewport: {width: 390, height: 844}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto('file:///home/user/interview/'+n+'-web/index.html'); await p.screenshot({path:n+'-0.png',fullPage:true});
  const click=id=>p.evaluate(i=>document.getElementById(i).click(),id);
  const heads=[];
  for(let i=0;i<12;i++){ await click('next'); await p.waitForTimeout(150);
    heads.push(await p.evaluate(()=>(document.querySelector('main h1,main h2')||{}).textContent+' ['+document.getElementById('stepinfo').textContent+'|'+document.getElementById('next').textContent+']'));
    if(i==0){ await p.evaluate(()=>{const c=document.querySelector('main input[type=radio],main .opt,main button.chip'); if(c) c.click(); const t=document.querySelector('main textarea'); if(t){t.value='Prueba'; t.dispatchEvent(new Event('input',{bubbles:true}));}}); await p.screenshot({path:n+'-1.png',fullPage:true}); }
    if(heads[heads.length-1].startsWith('Tus papeles')) await p.screenshot({path:n+'-docs.png',fullPage:true}); }
  console.log(heads.join('\n')); await p.screenshot({path:n+'-end.png',fullPage:true});
  console.log(await p.evaluate(()=>[...document.querySelectorAll('main button, main a.btn')].map(b=>b.id+':'+b.textContent.trim()).join(' | ')));
  console.log((await p.evaluate(()=>buildPrompt())).slice(0,600));
  // back navigation from end
  await click('back'); await p.waitForTimeout(150); console.log('back ->', await p.evaluate(()=>(document.querySelector('main h2')||{}).textContent));
  console.log('errors',errs); await p.close(); }
 await b.close(); })();
