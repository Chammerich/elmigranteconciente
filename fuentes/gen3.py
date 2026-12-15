import re,json,html
src=open('gen_core.py').read()
D={}
for ln in open('tr.txt',encoding='utf-8').read().splitlines():
    if not ln.strip(): continue
    p=ln.split('|'); assert len(p)==3,ln; D[p[0]]={'de':p[0],'es':p[1],'en':p[2]}
keys=json.load(open('keys.json'))
same={'8:00','11:30','15:00','Calle Mayor 12','Oficina Sants','Obra Gràcia','—','Apple Pay, Google Pay'}
miss=[k for k in keys if k not in D and k not in same]; assert not miss,miss
bodies={};titles={}
for L in ('es','en','de'):
    tr=lambda t,L=L: D[t][L] if t in D else t
    g={'TR':tr}; exec(src,g); page=g['page']
    body=page[page.index('<main>')+6:page.index('</main>')]
    body=re.sub(r'<(h1|h2|p|figcaption|th scope="col")( class="lead")?>([^<]+)</',lambda m:f'<{m.group(1)}{m.group(2) or ""}>{html.escape(tr(html.unescape(m.group(3))),quote=False)}</',body)
    body=body.replace('id="ah"',f'id="ah-{L}"').replace('url(#ah)',f'url(#ah-{L})')
    bodies[L]=body; titles[L]=tr('Einsatz-App für Reinigungsdienste: Struktur und Datenflüsse')
    if L=='de': head=page[:page.index('<main>')]
head=head.replace('<html lang="de">','<html lang="es">').replace('<title>'+titles['de'],'<title>'+titles['es'])
head=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Concepto general de una aplicación para coordinar servicios de limpieza con portal del cliente, app del equipo y consola de gestión. Diagramas de estructura, modelo de datos, flujos de datos, mensajes y pago, tabla de funciones e informes. Disponible en español, inglés y alemán con selector de idioma.">',head)
css='''.lang{position:sticky;top:0;z-index:5;display:flex;justify-content:flex-end;gap:6px;padding:10px 22px;background:var(--bg);border-bottom:1px solid var(--line)}
.lang button{font:inherit;font-size:15px;font-weight:650;min-height:44px;padding:8px 16px;border-radius:999px;border:1.5px solid var(--line);background:var(--fill);color:var(--ink);cursor:pointer}
.lang button[aria-pressed="true"]{background:var(--acc);border-color:var(--acc);color:var(--bg)}
.lang button:focus-visible{outline:3px solid var(--acc);outline-offset:2px}
main[hidden]{display:none}
'''
head=head.replace('</style>',css+'</style>')
nav='<nav class="lang" aria-label="Idioma / Language / Sprache"><button type="button" data-l="es" aria-pressed="true">Español</button><button type="button" data-l="en" aria-pressed="false">English</button><button type="button" data-l="de" aria-pressed="false">Deutsch</button></nav>'
mains=''.join(f'<main lang="{L}" data-l="{L}"{"" if L=="es" else " hidden"}>{bodies[L]}</main>' for L in ('es','en','de'))
js='<script>(function(){var T='+json.dumps(titles,ensure_ascii=False)+';function set(l){document.querySelectorAll("main").forEach(function(m){m.hidden=m.dataset.l!==l});document.querySelectorAll(".lang button").forEach(function(b){b.setAttribute("aria-pressed",b.dataset.l===l)});document.documentElement.lang=l;document.title=T[l];try{history.replaceState(null,"","#"+l)}catch(e){}}document.querySelectorAll(".lang button").forEach(function(b){b.addEventListener("click",function(){set(b.dataset.l)})});var h=location.hash.slice(1);if(T[h]&&h!=="es")set(h)})();</script>'
out=head+nav+mains+js+'</body></html>'
open('/home/user/interview/ag-app/index.html','w',encoding='utf-8').write(out); print(len(out))
