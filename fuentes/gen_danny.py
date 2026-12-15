import json,re,sys
D='/tmp/claude-0/s/986611655572/scratchpad/'
src=open('/home/user/interview/perfil/index.html',encoding='utf-8').read()
J=lambda x: json.dumps(x,ensure_ascii=False)
def q(t,x,o=None,n=0,h=None,i=None): return (t,x,o,n,h,i)
exec(open(D+sys.argv[1],encoding='utf-8').read())
n=0; rows=[]
for k,title,qs in SEC:
    out=[]
    for (t,x,o,note,h,fid) in qs:
        if o: assert o in O,o
        if fid: num=""; qid=fid
        else: n+=1; num=n; qid="e%d"%n
        out.append([qid,num,t,"",x,"",o,note,"",h or "",""])
    rows.append(" {k:%s,de:\"\",es:%s,en:\"\",q:%s}"%(J(k),J(title),J(out)))
S_js="const S = [\n"+",\n".join(rows)+"\n];\n"
O_js="const O = {\n"+",\n".join("  %s:%s"%(k,J([["",x,""] for x in v])) for k,v in O.items())+"\n};\n"
DOCL_js="const DOCL = [\n"+",\n".join(" {g:%s, items:%s}"%(J(g),J(it)) for g,it in DOCL)+"\n];\n"
NODOCS=CFG['nodocs']; NSEC=len(SEC)+(0 if NODOCS else 1)
exec(open(D+'agq_uix.py',encoding='utf-8').read().replace('"Envíaselo a Christian"','"Envíaselo a Christian"'))
UIX.update(UIXF(NSEC))
s=src
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep('<title>Perfil profesional y financiero</title>','<title>%s</title>'%CFG['title'])
cut('const O = {','const S = [',O_js)
cut('const S = [','const LI = ',S_js)
cut('Object.assign(UI.es, ','const ON_SITE','Object.assign(UI.es, '+J(UIX)+');\n')
rep('const KEY = "perfil-mad-v1";','const KEY = "%s";'%CFG['key'])
cut('const DOCL = [','let docs = [];',DOCL_js)
rep('L.push("# Perfil profesional y financiero", "");','L.push("# %s", "");'%CFG['md'])
rep('base para el asesoramiento profesional y financiero',CFG['fin'])
rep('return "perfil-" + (slug || "respuestas")','return "danny-" + (slug || "%s")'%CFG['slug'])
rep('const md = buildMd(false), hasDocs = docs.length > 0;','const md = buildPrompt();')
done=open(D+'agq_done.js',encoding='utf-8').read()
assert '"Respuestas sobre mi empresa"' in done and '"cuestionario-"' in done
done=done.replace('"Respuestas sobre mi empresa"',J(CFG['share'])).replace('.replace("cuestionario-", "respuestas-")','')
cut('  // 1. Save on the phone','  const det = el("details")',done)
rep('const det = el("details"); det.append','const det = el("details"); det.id = "prev"; det.append')
rep('function fileName(ext){','function buildPrompt(){\n  return '+J(PROMPT)+' + "\\n\\n" + buildMd(true);\n}\nfunction fileName(ext){')
rep('      fl.append(fi); row.append(fl); box.append(row);','      box.append(row);')
rep('L.push("- **Documentos adjuntos:** " + docs.length);','')
rep('L.push("- **Nombre:** " + ((st.a.name || "").trim() || "—"));','L.push("- **Nombre:** Danny");')
rep('"lo tiene, sin adjuntar"','"lo tengo"')
rep('"NO lo tiene"','"no lo tengo"')
rep('main.append(sum);\n  allGroups()','allGroups()')
if NODOCS:
    rep('const DOCS = S.length + 1, LAST = S.length + 2;','const DOCS = S.length + 1, LAST = S.length + 2, NPART = S.length;')
    rep('st.step = Math.max(0, Math.min(LAST, st.step + d)); }','st.step = Math.max(0, Math.min(LAST, st.step + d)); if(st.step === DOCS) st.step += d > 0 ? 1 : -1; }')
    s,k=re.subn(r'step\(st\.step, DOCS,','step(st.step, NPART,',s); assert k==2,k
    rep(', DOCS) / DOCS * 100',', NPART) / NPART * 100')
    rep('(st.step === DOCS ? t.finish : t.next)','(st.step === NPART ? t.finish : t.next)')
out='/home/user/interview/'+CFG['out']
import os
os.makedirs(out,exist_ok=True); os.makedirs(out+'-web',exist_ok=True)
open(out+'/index.html','w',encoding='utf-8').write(s)
j=open(D+'jszip.min.js').read()
tag='<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'
assert s.count(tag)==1; s=s.replace(tag,'<script>'+j+'</script>')
s,k=re.subn(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts.googleapis.com[^>]*>\n','',s); assert k==1
if 'name="robots"' not in s: s=s.replace('<title>','<meta name="robots" content="noindex, nofollow">\n<title>',1)
open(out+'-web/index.html','w',encoding='utf-8').write(s)
print(CFG['out'],'questions',n,'sections',len(SEC),'robots' , s.count('name="robots"'))
