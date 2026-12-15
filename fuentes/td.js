const {chromium} = require('playwright');
(async () => { const b = await chromium.launch(); const p = await b.newPage({viewport: {width: 1280, height: 900}});
  for (const l of ['es','en']) { await p.goto('file:///home/user/interview/ag-app/index.html#'+l); await p.reload();
    const figs = await p.$$('main[data-l="'+l+'"] figure');
    for (let i = 0; i < figs.length; i++) await figs[i].screenshot({path: l + (i + 1) + '.png'}); }
  await b.close(); })();
