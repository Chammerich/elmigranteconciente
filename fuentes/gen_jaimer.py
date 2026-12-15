import json,re
src=open('/home/user/interview/perfil/index.html',encoding='utf-8').read()
J=lambda x: json.dumps(x,ensure_ascii=False)
O={
 'lvl':["Ninguno","Principiante","Básico","Intermedio","Bueno","Muy bueno"],
 'yn':["Sí","No"],'ynu':["Sí","No","No lo sé"],'ymn':["Sí","Quizás","No"],'ysn':["Sí","Un poco","No"],
 'pc':["Ninguna","Poca","Buena","Muy buena"],
 'permiso':["Sí, puedo trabajar","Está en trámite","No","No lo sé"],
 'sit':["Trabajo con contrato","Trabajo por mi cuenta","Trabajo sin contrato","Estoy sin trabajo","Estudio","Otra"],
 'prisa':["Necesito trabajar cuanto antes","Puedo esperar un poco al trabajo adecuado","Primero quiero formarme"],
 'sect':["Seguridad y vigilancia","Logística y almacén","Transporte y conducción","Comercio y ventas","Atención al cliente","Hostelería","Construcción y oficios","Mantenimiento y mecánica","Industria y producción","Administración y oficina","Encargado o jefe de equipo","Otro"],
 'jornada':["Completa","Parcial","Me da igual"],
 'movil':["Solo mi ciudad","Mi provincia","Toda España","También otro país"],
 'commute':["Hasta 30 minutos","Hasta 60 minutos","Más de 60 minutos"],
 'study':["No","Empezados","Terminados"],'docs':["Sí","En parte","No"],'recog':["Sí","En parte","En trámite","No","No lo sé"],
 'fuerza':["Ejército Nacional","Armada","Fuerza Aérea","Policía Nacional","Otra"],
 'modal':["Servicio militar obligatorio","Soldado profesional","Suboficial","Oficial","Otra"],
 'mando':["No tuve personas a mi cargo","De 1 a 5","De 6 a 20","De 21 a 50","Más de 50"],
 'milhab':["Conducción de vehículos pesados","Mecánica y mantenimiento","Logística, almacén y suministros","Comunicaciones y radio","Primeros auxilios","Informática","Instrucción y formación de personal","Seguridad y vigilancia","Planificación y coordinación","Administración y documentación","Otras"],
 'salida':["Terminé el servicio obligatorio","Retiro voluntario","Retiro con asignación o pensión","Otra"],
 'mildoc':["Libreta militar","Certificado de tiempo de servicio","Hoja de vida o extracto militar","Diplomas de cursos","Ninguno"],
 'socio':["Yo solo","Con un socio","Negocio familiar"],
 'emp':["Ninguno","1 o 2","De 3 a 5","Más de 5"],
 'tareas':["Atención al cliente y ventas","Compras y trato con proveedores","Caja y cobros","Inventario y pedidos","Contabilidad y facturas","Contratar y dirigir empleados","Publicidad y redes sociales","Reparto o entregas","Trámites y permisos","Otras"],
 'cierre':["Sigue abierto","Lo vendí o traspasé","Lo cerré","Lo lleva un familiar"],
 'fields':["Hostelería / restaurante / cocina","Hotel / turismo","Limpieza","Almacén / logística","Transporte / reparto","Construcción / oficios","Producción / industria","Ventas / comercio","Agricultura","Oficina / administración","Informática","Cuidados / asistencia","Seguridad","Otros"],
 'phys':["Sí","Con limitaciones","No"],
 'team':["Mejor solo","Mejor en equipo","Las dos cosas"],
 'lider':["Sí, me gusta dirigir","Puedo hacerlo si hace falta","Prefiero no dirigir"],
 'cv':["Sí, actualizado","Sí, pero antiguo","No"],
 'foto':["Sí","No, pero puedo hacerme una","No"],
 'li':["Sí, y lo uso","Sí, pero vacío o antiguo","No"],
 'limil':["Sí, con detalle","Sí, de forma general","No"],
 'red':["Muy pocos","Algunos","Muchos"],
 'portal':["InfoJobs","LinkedIn","Indeed","Empresas de trabajo temporal","Oficina de empleo","Contactos personales","Ninguno todavía"],
 'cand':["Ninguna","De 1 a 10","De 11 a 30","Más de 30"],
 'horas':["Menos de 3 horas","De 3 a 6 horas","De 6 a 10 horas","Más de 10 horas"],
 'tipoperm':["Residencia temporal y trabajo por cuenta ajena","Residencia y trabajo por cuenta propia","Arraigo","Regularización extraordinaria","Protección internacional o razones humanitarias","Familiar de ciudadano de la UE","Larga duración","Otro","No lo sé"],
 'entr':["Ninguna","1 o 2","3 o más"],
 'ayuda':["Redactar el currículum","Crear o mejorar LinkedIn","Encontrar ofertas adecuadas","Cartas de presentación","Preparar entrevistas","Homologar mis títulos","Formación","Otra"],
}
def q(t,x,o=None,n=0,h=None,i=None): return (t,x,o,n,h,i)
exec(open('/tmp/claude-0/s/986611655572/scratchpad/jaimer_sec.py',encoding='utf-8').read())
n=0; rows=[]
for k,title,qs in SEC:
    out=[]
    for (t,x,o,note,h,fid) in qs:
        if fid: num=""; qid=fid
        else: n+=1; num=n; qid="e%d"%n
        out.append([qid,num,t,"",x,"",o,note,"",h or "",""])
    rows.append(" {k:%s,de:\"\",es:%s,en:\"\",q:%s}"%(J(k),J(title),J(out)))
S_js="const S = [\n"+",\n".join(rows)+"\n];\n"
O_js="const O = {\n"+",\n".join("  %s:%s"%(k,J([["",x,""] for x in v])) for k,v in O.items())+"\n};\n"
DOCL_js="const DOCL = [\n"+",\n".join(" {g:%s, items:%s}"%(J(g),J(it)) for g,it in DOCL)+"\n];\n"
NSEC=len(SEC)+1
exec(open('/tmp/claude-0/s/986611655572/scratchpad/jaimer_uix.py',encoding='utf-8').read())
s=src
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep('<title>Perfil profesional y financiero</title>','<title>Tu próximo paso profesional</title>')
cut('const O = {','const S = [',O_js)
cut('const S = [','const LI = ',S_js)
cut('Object.assign(UI.es, ','const ON_SITE','Object.assign(UI.es, '+J(UIX)+');\n')
rep('const KEY = "perfil-mad-v1";','const KEY = "jaimer-v1";')
cut('const DOCL = [','let docs = [];',DOCL_js)
rep('L.push("# Perfil profesional y financiero", "");','L.push("# Cuestionario de desarrollo profesional", "");')
rep('base para el asesoramiento profesional y financiero','base para una estrategia profesional a medio plazo')
rep('"**Fecha de caducidad de la TIE**  "','"**Fecha de caducidad del permiso de residencia**  "')
rep('return "perfil-" + (slug || "respuestas")','return "cuestionario-" + (slug || "jaimer")')
D='/tmp/claude-0/s/986611655572/scratchpad/'
PROMPT=open(D+'jaimer_prompt.txt',encoding='utf-8').read()
rep('const md = buildMd(false), hasDocs = docs.length > 0;','const md = buildPrompt();')
cut('  // 1. Save on the phone','  const det = el("details")',open(D+'jaimer_done.js',encoding='utf-8').read())
rep('const det = el("details"); det.append','const det = el("details"); det.id = "prev"; det.append')
rep('function fileName(ext){','function buildPrompt(){\n  return '+J(PROMPT)+' + "\\n" + buildMd(true);\n}\nfunction fileName(ext){')
rep('      fl.append(fi); row.append(fl); box.append(row);','      box.append(row);')
rep('L.push("- **Documentos adjuntos:** " + docs.length);','')
rep('"lo tiene, sin adjuntar"','"lo tengo"')
rep('"NO lo tiene"','"no lo tengo"')
rep('main.append(sum);\n  allGroups()','allGroups()')
open('/home/user/interview/jaimer/index.html','w',encoding='utf-8').write(s)
j=open('/tmp/claude-0/s/986611655572/scratchpad/jszip.min.js').read()
tag='<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'
assert s.count(tag)==1; s=s.replace(tag,'<script>'+j+'</script>')
s,k=re.subn(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts.googleapis.com[^>]*>\n','',s); assert k==1
open('/home/user/interview/jaimer-web/index.html','w',encoding='utf-8').write(s)
print('questions',n,'sections',len(SEC))
