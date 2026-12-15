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
SEC=[
("A","Tus datos",[
 q("t","Nombre y apellidos",i="name"),
 q("n","Edad"),
 q("t","Barrio o municipio donde vives",h="Barcelona o alrededores"),
 q("tel","Teléfono"),
 q("mail","Correo electrónico",h="El que quieras usar en el currículum",i="email"),
 q("t","Nacionalidad o nacionalidades"),
 q("t","¿Desde cuándo vives en España?",h="Mes y año"),
 q("c","¿Tienes permiso para trabajar en España?","permiso"),
 q("c","Tipo de permiso de residencia","tipoperm",1,"Mira lo que pone en tu tarjeta (TIE). Si no estás seguro, elige «No lo sé» y copia en detalles lo que pone."),
 q("c","¿Tu permiso te deja trabajar en cualquier sector y en toda España?","ynu",0,"Algunos permisos iniciales están limitados a un sector o a una provincia"),
 q("t","Idiomas que hablas"),
 q("c","Nivel de catalán","lvl",0,"En Barcelona muchas ofertas lo piden o lo valoran"),
 q("c","Nivel de inglés","lvl"),
 q("t","Carné de conducir: clases y país",h="Por ejemplo: B y C, colombiano")]),
("B","Tu objetivo",[
 q("a","¿Qué puesto o tipo de trabajo buscas?",h="Puedes poner varios, del que más te gusta al que menos"),
 q("m","Sectores que te interesan","sect",1),
 q("a","¿Qué trabajos no quieres hacer?"),
 q("c","Tu situación laboral ahora","sit",1),
 q("c","¿Cuánta prisa tienes?","prisa"),
 q("n","Salario neto mensual que esperas (euros)"),
 q("c","Jornada que prefieres","jornada"),
 q("c","¿Puedes trabajar por turnos, de noche o en fin de semana?","ymn",1),
 q("c","¿Dónde estás dispuesto a trabajar?","movil"),
 q("c","Tiempo máximo de viaje al trabajo","commute"),
 q("t","¿Desde cuándo puedes empezar?")]),
("C","Estudios y formación",[
 q("t","Título escolar más alto que tienes",h="Por ejemplo: bachiller"),
 q("c","¿Has terminado una formación técnica o profesional?","yn",1,"En el campo de detalles, indica cuál y dónde"),
 q("c","Estudios universitarios","study",1),
 q("a","Otros cursos y certificados",h="Fuera del ejército. Los cursos militares van en la parte siguiente."),
 q("c","¿Tienes los títulos y certificados contigo?","docs"),
 q("c","¿Están homologados o reconocidos en España?","recog")]),
("D","Tu etapa militar",[
 q("c","Fuerza en la que serviste","fuerza",1),
 q("c","Modalidad","modal",1),
 q("t","Grado más alto que alcanzaste"),
 q("t","Fechas de inicio y de fin",h="Mes y año de cada una"),
 q("a","Unidades y lugares de destino",h="En orden, con los años aproximados"),
 q("t","Especialidad o arma",h="Por ejemplo: infantería, logística, comunicaciones, ingenieros, sanidad, mecánica"),
 q("a","Tus funciones principales",h="¿Qué hacías en el día a día? Cuéntalo con palabras sencillas, como se lo explicarías a alguien que no conoce el ejército."),
 q("c","Personas que tuviste a tu cargo","mando"),
 q("a","Material, vehículos o dinero bajo tu responsabilidad",h="Por ejemplo: un almacén, una flota de vehículos, armamento, un presupuesto"),
 q("a","Cursos y formaciones dentro de la fuerza",h="Nombre del curso, año y duración si la recuerdas"),
 q("m","Habilidades que aprendiste","milhab",1),
 q("a","Condecoraciones, felicitaciones o reconocimientos"),
 q("a","Los logros de esa etapa de los que estás más orgulloso"),
 q("c","Cómo terminó tu etapa militar","salida",1),
 q("m","Documentos que tienes de esa etapa","mildoc"),
 q("a","¿Hay algo de esa etapa que prefieres no incluir en el currículum?",h="Lo respetamos sin preguntar por qué")]),
("E","Tu negocio propio",[
 q("t","Tipo de negocio",h="Por ejemplo: tienda de ropa, de alimentación, ferretería, papelería, repuestos"),
 q("t","Nombre del negocio"),
 q("t","Ciudad y país"),
 q("t","Fechas de apertura y de cierre",h="Mes y año. Si sigue abierto, indícalo."),
 q("c","¿Con quién lo llevabas?","socio"),
 q("c","¿Estaba registrado oficialmente?","ynu",0,"Por ejemplo en la Cámara de Comercio"),
 q("c","Empleados que tenías","emp"),
 q("a","¿Qué vendías y quiénes eran tus clientes?"),
 q("m","Tareas que hacías tú mismo","tareas",1),
 q("t","Herramientas que usabas",h="Por ejemplo: caja registradora, datáfono, Excel, programa de facturas, WhatsApp para pedidos"),
 q("t","Ventas aproximadas al mes",h="Opcional. Sirve para mostrar el tamaño del negocio."),
 q("a","Tu mayor logro con el negocio",h="Por ejemplo: aumentar las ventas, abrir un segundo local, conseguir clientes fijos"),
 q("a","La mayor dificultad y cómo la resolviste"),
 q("c","Situación actual del negocio","cierre",1),
 q("a","Lo más importante que aprendiste como dueño de un negocio")]),
("F","Otros trabajos",[
 q("a","Otros trabajos que has tenido",h="Por cada uno: puesto, empresa, país y fechas"),
 q("a","Tareas que hacías en esos trabajos"),
 q("m","Sectores en los que tienes experiencia","fields",1),
 q("a","Trabajos que has tenido desde que vives en España"),
 q("t","El trabajo que más te ha gustado y por qué")]),
("G","Tus habilidades y puntos fuertes",[
 q("c","Experiencia con ordenadores","pc"),
 q("c","Manejo de Word, Excel u otros programas","pc",1),
 q("c","¿Manejas herramientas y máquinas?","ysn",1),
 q("c","¿Puedes hacer trabajos físicamente duros?","phys"),
 q("c","¿Se te da bien tratar con clientes y con personas?","ysn"),
 q("c","¿Te gusta dirigir a otras personas?","lider"),
 q("c","¿Prefieres trabajar solo o en equipo?","team"),
 q("a","Tus tres puntos fuertes"),
 q("a","¿Qué dirían de ti tus antiguos jefes, compañeros o clientes?"),
 q("a","Una situación difícil que resolviste bien",h="En el ejército, en el negocio o en otro trabajo. Las empresas preguntan esto en las entrevistas.")]),
("H","Tu currículum",[
 q("c","¿Tienes ya un currículum?","cv"),
 q("c","¿Tienes una foto de aspecto profesional?","foto",0,"Fondo claro, buena luz, ropa formal."),
 q("a","Descríbete como profesional en dos o tres frases",h="No tiene que quedar perfecto. La IA lo pulirá después."),
 q("a","Personas que pueden dar referencias de ti",h="Nombre, cargo y relación contigo. Por ejemplo un antiguo superior, un proveedor o un cliente."),
 q("t","Aficiones, deporte o voluntariado")]),
("I","LinkedIn y presencia en internet",[
 q("c","¿Tienes perfil en LinkedIn?","li"),
 q("t","Enlace o nombre de tu perfil",h="Si lo tienes"),
 q("t","¿Cómo te gustaría presentarte en una línea?",h="Por ejemplo: «Responsable de logística con 10 años de experiencia en gestión de equipos»"),
 q("c","¿Quieres que tu etapa militar aparezca en LinkedIn?","limil",0,"LinkedIn es público. Tú decides cuánto se cuenta."),
 q("c","¿Quieres que aparezca tu negocio propio?","yn"),
 q("c","Contactos profesionales que podrías añadir","red",0,"Antiguos compañeros, proveedores, clientes, conocidos"),
 q("c","¿Estarías dispuesto a publicar o comentar de vez en cuando?","ymn"),
 q("t","Otras redes o páginas donde apareces profesionalmente")]),
("J","Tu búsqueda de trabajo",[
 q("m","¿Dónde has buscado trabajo hasta ahora?","portal",1),
 q("c","Candidaturas enviadas en los últimos tres meses","cand"),
 q("c","Entrevistas que has conseguido","entr"),
 q("a","¿Qué crees que está fallando?"),
 q("c","¿Estás inscrito como demandante de empleo en el SOC?","ynu",0,"El SOC es el servicio de empleo de Cataluña"),
 q("m","¿En qué necesitas ayuda?","ayuda",1),
 q("a","Formación que te interesaría hacer"),
 q("c","¿Te interesa un curso gratuito de catalán?","ymn"),
 q("c","Tiempo a la semana que puedes dedicar a formarte","horas"),
 q("a","Obstáculos que debamos tener en cuenta",h="Por ejemplo: horarios, familia, salud, transporte")]),
("K","Tu futuro",[
 q("a","¿Dónde quieres estar profesionalmente dentro de un año?"),
 q("a","¿Y dentro de tres años?"),
 q("a","¿Qué estás dispuesto a invertir para lograrlo?",h="Tiempo, formación, cambio de ciudad…")]),
("Z","Pregunta final",[
 q("a","¿Qué más debemos saber de ti para encontrar un trabajo que encaje contigo?",i="final")]),
]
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
DOCL=[
 ("Para el currículum",[["foto","Foto profesional","Fondo claro, buena luz, ropa formal"],["cv","Currículum actual","Si ya tienes uno, aunque sea antiguo"],["car","Carné de conducir"],["rec","Cartas de recomendación"]]),
 ("Etapa militar",[["lib","Libreta militar"],["tie2","Certificado de tiempo de servicio"],["hoja","Hoja de vida o extracto militar"],["curm","Diplomas de cursos militares"],["cond","Condecoraciones o felicitaciones"]]),
 ("Negocio propio",[["cam","Registro del negocio","Por ejemplo Cámara de Comercio o RUT"],["fneg","Fotos del negocio","Ayudan a mostrar lo que construiste"]]),
 ("Estudios y otros trabajos",[["bach","Diploma de bachiller"],["tit","Títulos técnicos o universitarios"],["cur","Certificados de cursos"],["hom","Homologación de títulos","Solicitud o resolución"],["lab","Certificados laborales"]]),
 ("Identidad y permiso",[["pas","Pasaporte","Página de datos"],["tie","Permiso de residencia y trabajo","Por las dos caras"]]),
]
DOCL_js="const DOCL = [\n"+",\n".join(" {g:%s, items:%s}"%(J(g),J(it)) for g,it in DOCL)+"\n];\n"
NSEC=len(SEC)+1
exec(open('/tmp/claude-0/s/986611655572/scratchpad/erick_uix.py',encoding='utf-8').read())
s=src
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep('<title>Perfil profesional y financiero</title>','<title>Perfil profesional de Erick</title>')
cut('const O = {','const S = [',O_js)
cut('const S = [','const LI = ',S_js)
cut('Object.assign(UI.es, ','const ON_SITE','Object.assign(UI.es, '+J(UIX)+');\n')
rep('const KEY = "perfil-mad-v1";','const KEY = "erick-cv-v1";')
cut('const DOCL = [','let docs = [];',DOCL_js)
rep('L.push("# Perfil profesional y financiero", "");','L.push("# Perfil profesional: currículum, LinkedIn y búsqueda de empleo", "");')
rep('base para el asesoramiento profesional y financiero','base para el currículum, el perfil de LinkedIn y la búsqueda de empleo')
rep('"**Fecha de caducidad de la TIE**  "','"**Fecha de caducidad del permiso de residencia**  "')
rep('return "perfil-" + (slug || "respuestas")','return "texto-ia-" + (slug || "erick")')
D='/tmp/claude-0/s/986611655572/scratchpad/'
PROMPT=open(D+'erick_prompt.txt',encoding='utf-8').read()
rep('const md = buildMd(false), hasDocs = docs.length > 0;','const md = buildPrompt();')
cut('  // 1. Save on the phone','  const det = el("details")',open(D+'erick_done.js',encoding='utf-8').read())
rep('const det = el("details"); det.append','const det = el("details"); det.id = "prev"; det.append')
rep('function fileName(ext){','function buildPrompt(){\n  return '+J(PROMPT)+' + "\\n" + buildMd(true);\n}\nfunction fileName(ext){')
rep('      fl.append(fi); row.append(fl); box.append(row);','      box.append(row);')
rep('L.push("- **Documentos adjuntos:** " + docs.length);','')
rep('"lo tiene, sin adjuntar"','"lo tengo"')
rep('"NO lo tiene"','"no lo tengo"')
rep('main.append(sum);\n  allGroups()','allGroups()')
open('/home/user/interview/erick/index.html','w',encoding='utf-8').write(s)
j=open('/tmp/claude-0/s/986611655572/scratchpad/jszip.min.js').read()
tag='<script src="https://cdnjs.cloudflare.com/ajax/libs/jszip/3.10.1/jszip.min.js"></script>'
assert s.count(tag)==1; s=s.replace(tag,'<script>'+j+'</script>')
s,k=re.subn(r'<link rel="preconnect"[^>]*>\n<link href="https://fonts.googleapis.com[^>]*>\n','',s); assert k==1
open('/home/user/interview/erick-web/index.html','w',encoding='utf-8').write(s)
print('questions',n,'sections',len(SEC))
