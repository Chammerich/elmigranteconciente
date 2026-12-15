import json,re
src=open('/home/user/interview/index.html',encoding='utf-8').read()
J=lambda x: json.dumps(x,ensure_ascii=False)

O={
 'lvl':["Ninguno","Principiante","Básico","Intermedio","Bueno","Muy bueno"],
 'yn':["Sí","No"],
 'ynu':["Sí","No","No lo sé"],
 'ymn':["Sí","Quizás","No"],
 'ysn':["Sí","Un poco","No"],
 'ynna':["Sí","No","No aplica"],
 'pc':["Ninguna","Poca","Buena","Muy buena"],
 'civil':["Soltero/a","Casado/a o pareja de hecho","Separado/a o divorciado/a","Viudo/a"],
 'permit':["Residencia y trabajo por cuenta ajena","Residencia y trabajo por cuenta propia","Arraigo (social, laboral, familiar o para la formación)","Regularización extraordinaria 2026","Protección internacional o solicitud en trámite","Residencia de larga duración","Familiar de ciudadano de la UE o español","Estancia por estudios","Nacionalidad española","Otra","No lo sé"],
 'work':["Sí, sin límites","Sí, con límites de sector, zona u horas","No","No lo sé"],
 'nac':["No","En preparación","Presentada, en trámite","Concedida"],
 'padron':["Sí","No, en otro municipio","No estoy empadronado","No lo sé"],
 'study':["No","Iniciados","Terminados"],
 'docs':["Sí","En parte","No"],
 'recog':["Sí","En parte","En trámite","No","No lo sé"],
 'sit':["Trabajo por cuenta ajena con contrato","Trabajo por cuenta propia (autónomo)","Trabajo sin contrato","Desempleado","Estudiante","Otra"],
 'contr':["Indefinido","Temporal","Fijo discontinuo","Sin contrato","No aplica"],
 'fields':["Hostelería / restaurante / cocina","Hotel / turismo","Limpieza / pisos","Almacén / logística","Transporte / reparto","Construcción / oficios","Producción / industria","Ventas / comercio","Agricultura","Oficina / administración","Informática","Cuidados / asistencia","Otros"],
 'phys':["Sí","Con limitaciones","No"],
 'drive':["Bicicleta","Moto","Coche","Ninguno"],
 'team':["Solo","En equipo","Indistinto"],
 'rel':["Fiable","Puntual","Organizado"],
 'inter':["Oficios","Técnica","Hostelería","Comercio","Logística","Turismo","Oficina"],
 'speed':["Trabajar cuanto antes","Primero formación","Las dos cosas a la vez"],
 'commute':["Hasta 30 minutos","Hasta 60 minutos","Más de 60 minutos"],
 'transp':["Ninguno","Bicicleta","Moto","Coche","Abono de transporte"],
 'aloj':["Habitación alquilada","Piso alquilado a su nombre","Piso compartido","Vivienda de familiares o amigos","Vivienda en propiedad","Otro"],
 'ing':["Salario con contrato","Trabajo por cuenta propia","Trabajo sin contrato","Prestación o subsidio","Ayuda de familiares","Alquileres u otras rentas","Otros"],
 'estab':["Sí","Varían un poco","Varían mucho"],
 'finmes':["Sobra dinero","Queda lo justo","Falta dinero"],
 'cuentas':["En España","En Colombia","En otro país","Ninguna"],
 'meses':["Menos de 1 mes","1 o 2 meses","De 3 a 6 meses","Más de 6 meses"],
 'vis':["VIS (interés social)","VIP (interés prioritario)","No VIS","No lo sé"],
 'obra':["Sobre planos, obra no iniciada","En construcción","Terminada, sin entregar","Entregada","No lo sé"],
 'visita':["Sí, personalmente","Sí, otra persona de confianza","No"],
 'firm':["Formulario o carta de separación","Encargo fiduciario o vinculación a la fiducia","Promesa de compraventa","Escritura pública","Otros","No lo sé"],
 'titular':["Solo yo","Yo y otra persona","Otra persona en mi nombre","No lo sé"],
 'fijo':["Fijo","Puede cambiar","No lo sé"],
 'pagos':["Al día","Retraso de una o dos cuotas","Retraso de tres o más cuotas","Pagos suspendidos"],
 'resto':["Crédito hipotecario en Colombia","Leasing habitacional","Crédito en España","Ahorros propios","Subsidio de vivienda","Ayuda de familiares","No lo sé"],
 'cred':["Aprobado","Preaprobado","Solicitado, sin respuesta","No solicitado","Denegado"],
 'subs':["Sí, concedido","Solicitado","No","No lo sé"],
 'origen':["Ahorros de mi trabajo en España","Ahorros anteriores","Préstamo en España","Préstamo en Colombia","Dinero de familiares","Otros"],
 'envio':["Empresa de remesas","Transferencia bancaria internacional","Cuenta propia en Colombia","A través de un familiar","Otro"],
 'just':["Sí, todos","Algunos","No"],
 'fin':["Vivir en ella","Vivienda para familiares","Alquilarla","Inversión para vender","Aún no decidido"],
 'volver':["Sí, en menos de dos años","Sí, a más largo plazo","No","No lo sé"],
 'renta':["Sí, todos los años","Algún año","Nunca","No lo sé"],
 'm720':["Sí","No","No sé qué es"],
 'preoc':["Trabajo","Dinero o deudas","Vivienda en Madrid","La compra en Colombia","Permiso de residencia","Familia","Salud","Otro"],
}
MON="Importe aproximado. Indique la moneda: pesos colombianos (COP) o euros."
# (type, text, optset, note, hint, fixed_id)
def q(t,x,o=None,n=0,h=None,i=None): return (t,x,o,n,h,i)
SEC=[
("A","Datos personales",[
 q("t","Nombre y apellidos",i="name"),
 q("n","Edad"),
 q("t","Nacionalidad o nacionalidades"),
 q("t","Municipio y barrio de residencia",h="Por ejemplo: Madrid, Carabanchel"),
 q("tel","Teléfono"),
 q("mail","Correo electrónico",i="email"),
 q("t","Fecha de llegada a España",h="Mes y año"),
 q("c","Estado civil","civil"),
 q("a","Personas a su cargo",h="Indique quiénes son, su edad y si viven en España o en otro país. Si no hay ninguna, escriba «ninguna»."),
 q("t","Idiomas que habla"),
 q("c","Nivel de inglés","lvl")]),
("B","Residencia y permiso de trabajo",[
 q("c","Tipo de autorización de residencia actual","permit",1),
 q("c","¿La autorización le permite trabajar?","work",1),
 q("c","¿Tiene algún trámite de extranjería en curso?","ynu",1,"Renovación, modificación, recurso u otro"),
 q("c","¿Ha solicitado la nacionalidad española?","nac"),
 q("c","¿Dispone de número de la Seguridad Social?","ynu"),
 q("c","¿Está empadronado en el municipio donde vive?","padron"),
 q("c","¿Está inscrito como demandante de empleo?","yn")]),
("C","Estudios y formación",[
 q("t","Título escolar obtenido en su país de origen"),
 q("n","Años de escolarización"),
 q("c","¿Ha terminado una formación profesional?","yn"),
 q("t","En caso afirmativo, profesión"),
 q("c","Estudios universitarios","study",1),
 q("a","Otros cursos o certificados"),
 q("c","¿Dispone de los títulos o certificados?","docs"),
 q("c","¿Están homologados sus títulos en España?","recog")]),
("D","Situación y experiencia laboral",[
 q("c","Situación laboral actual","sit",1),
 q("t","Puesto y empresa actuales",h="Si no trabaja, déjelo en blanco"),
 q("c","Tipo de contrato actual","contr"),
 q("n","Horas de trabajo por semana"),
 q("t","Fecha de inicio del trabajo actual"),
 q("a","Trabajos anteriores",h="Por cada uno: puesto, país y duración"),
 q("a","Tareas realizadas"),
 q("m","Sectores en los que tiene experiencia","fields",1),
 q("t","Trabajo que más le ha gustado"),
 q("a","Capacidades en las que destaca"),
 q("c","¿Ha trabajado por cuenta propia o en un negocio familiar?","yn",1)]),
("E","Habilidades prácticas y competencias personales",[
 q("c","¿Maneja herramientas y máquinas?","ysn",1),
 q("c","¿Puede realizar trabajos físicamente exigentes?","phys"),
 q("c","Experiencia con ordenadores","pc"),
 q("c","Manejo de Word, Excel u otros programas","pc",1),
 q("t","Carné de conducir y clase",h="Indique si es español o de otro país"),
 q("m","Vehículos que sabe conducir","drive"),
 q("c","¿Tiene destreza manual?","ysn"),
 q("c","¿Tiene facilidad en el trato con personas y clientes?","ysn"),
 q("c","Preferencia de trabajo","team"),
 q("m","Cualidades que le describen","rel"),
 q("a","Tres puntos fuertes personales")]),
("F","Intereses y objetivos profesionales",[
 q("a","Trabajo que le gustaría realizar"),
 q("a","Trabajos que no desea realizar"),
 q("m","Áreas de interés","inter"),
 q("c","Prioridad actual","speed"),
 q("t","Profesión que desea aprender a largo plazo"),
 q("c","¿Está dispuesto a realizar una formación profesional?","ymn"),
 q("c","¿Está dispuesto a mejorar el inglés u otro idioma?","ymn")]),
("G","Condiciones de trabajo y disponibilidad",[
 q("t","Fecha a partir de la cual puede empezar un nuevo trabajo"),
 q("n","Horas semanales que desea trabajar"),
 q("c","¿Puede trabajar por turnos?","yn"),
 q("c","¿Puede trabajar los fines de semana?","yn"),
 q("c","Tiempo máximo de desplazamiento al trabajo","commute"),
 q("m","Medio de transporte propio","transp"),
 q("n","Salario neto mensual que espera (euros)"),
 q("c","¿Aceptaría un puesto inicial para ganar experiencia?","ymn")]),
("H","Apoyo y formación",[
 q("a","Ayuda que necesita para buscar o mejorar de trabajo"),
 q("c","¿Necesita ayuda para preparar su currículum?","yn"),
 q("c","¿Necesita apoyo con candidaturas y entrevistas de trabajo?","yn"),
 q("a","Formación que le interesaría"),
 q("a","Obstáculos personales u organizativos que deban tenerse en cuenta",h="Por ejemplo: cuidado de familiares, salud, horarios")]),
("I","Vivienda en Madrid",[
 q("c","Tipo de alojamiento","aloj"),
 q("n","Coste mensual de la vivienda, con suministros (euros)"),
 q("c","¿Tiene contrato de alquiler por escrito?","ynna"),
 q("c","¿Existe riesgo de tener que dejar la vivienda en los próximos meses?","ynu",1)]),
("J","Ingresos y gastos mensuales",[
 q("n","Ingresos netos mensuales totales (euros)"),
 q("m","Origen de los ingresos","ing",1),
 q("c","¿Son estables los ingresos de un mes a otro?","estab"),
 q("n","Gasto mensual en alimentación (euros)"),
 q("n","Gasto mensual en transporte (euros)"),
 q("n","Gasto mensual en teléfono e internet (euros)"),
 q("n","Dinero enviado cada mes a familiares (euros)"),
 q("n","Pago mensual por la vivienda de Colombia (euros, aproximado)"),
 q("n","Cuotas mensuales de préstamos y tarjetas (euros)"),
 q("t","Otros gastos fijos mensuales",h="Concepto e importe"),
 q("c","Situación al final de mes","finmes"),
 q("t","Ahorros disponibles hoy en España",h="Importe aproximado en euros"),
 q("t","Ahorros o dinero disponible en Colombia u otro país",h=MON),
 q("m","Cuentas bancarias","cuentas"),
 q("c","Tiempo que podría cubrir sus gastos sin ingresos","meses")]),
("K","Deudas y obligaciones",[
 q("c","¿Tiene préstamos o créditos en España?","yn"),
 q("a","Detalle de los préstamos",h="Por cada uno: entidad, importe pendiente, cuota mensual y fecha de finalización"),
 q("c","¿Tiene deudas de tarjetas de crédito o de pagos aplazados?","yn",1),
 q("c","¿Tiene deudas con familiares, amigos u otras personas?","yn",1),
 q("c","¿Tiene deudas en Colombia distintas de la vivienda?","yn",1),
 q("c","¿Tiene actualmente pagos atrasados o impagados?","yn",1),
 q("c","¿Ha recibido reclamaciones, avisos de cobro o embargos, o figura en un fichero de morosos?","ynu",1,"Por ejemplo ASNEF en España o DataCrédito en Colombia"),
 q("c","¿Es avalista o codeudor de otra persona?","yn",1),
 q("c","¿Alguna persona es avalista o codeudora de usted?","yn",1)]),
("L","Vivienda en Colombia: el inmueble",[
 q("t","Departamento"),
 q("t","Ciudad o municipio"),
 q("t","Barrio, localidad o zona",h="Añada la dirección si la conoce"),
 q("t","Nombre del proyecto o conjunto residencial"),
 q("t","Constructora o promotora"),
 q("c","Tipo de vivienda","vis"),
 q("t","Superficie y número de habitaciones",h="Por ejemplo: 62 m², 3 habitaciones"),
 q("t","Torre, piso y número de apartamento"),
 q("c","¿Incluye parqueadero o depósito?","ynu"),
 q("t","Estrato",h="Si lo conoce"),
 q("c","Estado actual de la obra","obra"),
 q("t","Fecha de entrega prevista en el contrato"),
 q("c","¿Se han comunicado retrasos o cambios de fecha?","ynu",1),
 q("c","¿Se ha visitado la obra?","visita")]),
("M","La compra: contrato y pagos",[
 q("t","Fecha de inicio de la compra",h="Fecha de la firma del primer documento"),
 q("m","Documentos firmados hasta ahora","firm"),
 q("t","Entidad fiduciaria",h="Nombre de la fiduciaria que recibe los pagos, si existe"),
 q("c","Titular o titulares de la compra","titular",1,"En el campo de detalles, indique quién y su parentesco"),
 q("t","Precio total de la vivienda",h=MON+" Si está fijado en salarios mínimos (SMMLV), indíquelo."),
 q("c","¿El precio es fijo o puede cambiar hasta la escritura?","fijo"),
 q("t","Importe total pagado hasta hoy",h=MON),
 q("t","Importe total de la cuota inicial acordada",h="La parte del precio que se paga durante la obra. "+MON),
 q("t","Cuota periódica actual",h="Importe, moneda y frecuencia"),
 q("t","Fecha del último pago realizado"),
 q("t","Fecha prevista del último pago de la cuota inicial"),
 q("c","Situación de los pagos","pagos",1),
 q("m","Forma prevista de pagar el resto del precio","resto"),
 q("c","Estado del crédito para el resto del precio","cred",1,"En el campo de detalles, indique la entidad"),
 q("c","¿Ha solicitado o recibido un subsidio de vivienda?","subs",1),
 q("m","Procedencia del dinero pagado hasta ahora","origen"),
 q("m","Medio utilizado para enviar el dinero a Colombia","envio"),
 q("c","¿Conserva los justificantes de los pagos?","just"),
 q("t","Persona que gestiona la compra en Colombia",h="Nombre y parentesco. Indique si dispone de un poder notarial."),
 q("c","¿Conoce la penalización por desistir o por incumplir los pagos?","ynu",1,"En el campo de detalles, indique el importe o el porcentaje"),
 q("c","¿Ha recibido avisos o requerimientos de la constructora o de la fiduciaria?","yn",1),
 q("c","¿Ha consultado la posibilidad de ceder o vender su posición en el contrato?","yn")]),
("N","Finalidad de la vivienda y situación fiscal",[
 q("c","Finalidad principal de la vivienda","fin"),
 q("c","¿Tiene previsto regresar a Colombia?","volver"),
 q("c","¿Ha presentado la declaración de la renta en España?","renta"),
 q("c","¿Ha declarado en España bienes o derechos en el extranjero (modelo 720)?","m720"),
 q("c","¿Presenta declaración de renta en Colombia (DIAN)?","ynu"),
 q("c","¿Posee otros bienes: inmuebles, vehículos, negocios o inversiones?","yn",1),
 q("c","¿Tiene algún seguro: vida, salud u otro?","yn",1),
 q("c","¿Ha recibido asesoramiento profesional sobre esta compra?","yn",1)]),
("O","Situación actual y preocupaciones",[
 q("m","Ámbitos que le preocupan en este momento","preoc"),
 q("a","Descripción de la situación que más le preocupa"),
 q("c","¿Existe una fecha límite o un plazo próximo?","yn",1,"En el campo de detalles, indique la fecha y de qué se trata"),
 q("a","Qué necesitaría resolver primero para estar más tranquilo"),
 q("c","¿Hay algo que prefiera tratar en persona y no por escrito?","yn")]),
("P","Perspectiva de futuro",[
 q("a","Situación profesional deseada dentro de un año"),
 q("a","Profesión deseada dentro de tres años"),
 q("a","Objetivo personal más importante"),
 q("a","Qué está dispuesto a invertir para lograrlo")]),
("Z","Pregunta final",[
 q("a","Qué más debe saberse para poder aconsejarle bien",i="final")]),
]
D={k:(t,qs) for k,t,qs in SEC}
O['penal']=["No","Sí, antiguos o ya cancelados","Sí, vigentes","Hay un procedimiento en curso","No lo sé"]
D['X']=("Antecedentes y sanciones",[
 q("c","¿Tiene antecedentes penales o policiales, en España o en otro país?","penal",1),
 q("c","¿Tiene multas o sanciones pendientes de pago?","yn",1,"De tráfico, Hacienda, Seguridad Social, extranjería u otras. En el campo de detalles, indique el motivo y el importe."),
 q("c","¿Ha tenido en el pasado multas o sanciones ya pagadas?","yn",1),
 q("c","¿Tiene algún procedimiento judicial o administrativo en curso?","ynu",1)])
t,qs=D['I']; qs+= [
 q("c","¿Entregó una fianza o depósito por la vivienda?","ynna",1,"En el campo de detalles, indique el importe y a quién se entregó"),
 q("c","¿Dispone de un justificante de la fianza o consta en el contrato?","ynu")]
ORDER=['O','A','B','X','I','J','K','L','M','N','C','D','E','F','G','H','P','Z']
SEC=[]
for i,k in enumerate(ORDER):
    t,qs=D[k]; SEC.append(('Z' if k=='Z' else chr(65+i),t,qs))
n=0; rows=[]
for k,title,qs in SEC:
    out=[]
    for (t,x,o,note,h,fid) in qs:
        if fid: num=""; qid=fid
        else: n+=1; num=n; qid="p%d"%n
        out.append([qid,num,t,"",x,"",o,note,"",h or "",""])
    rows.append(" {k:%s,de:\"\",es:%s,en:\"\",q:%s}"%(J(k),J(title),J(out)))
S_js="const S = [\n"+",\n".join(rows)+"\n];\n"
O_js="const O = {\n"+",\n".join("  %s:%s"%(k,J([["",x,""] for x in v])) for k,v in O.items())+"\n};\n"
DOCL=[
 ("Identidad y residencia",[["pas","Pasaporte","Página de datos"],["tie","TIE (Tarjeta de Identidad de Extranjero)","Por las dos caras"],["res","Resolución de la autorización de residencia"],["pad","Certificado de empadronamiento"],["ss","Documento del número de la Seguridad Social"]]),
 ("Trabajo y estudios",[["cv","Currículum actual"],["con","Contrato de trabajo actual"],["nom","Últimas tres nóminas"],["vida","Informe de vida laboral","De la Seguridad Social"],["tit","Títulos de estudios"],["cur","Certificados de cursos"]]),
 ("Ingresos y deudas",[["renta","Última declaración de la renta"],["ext","Extractos bancarios recientes","Últimos tres meses"],["pre","Contratos de préstamos o créditos"],["alq","Contrato de alquiler en Madrid"]]),
 ("Vivienda en Colombia",[["prom","Promesa de compraventa"],["fid","Contrato de encargo fiduciario o de vinculación"],["plan","Plan de pagos"],["comp","Comprobantes de los pagos realizados"],["est","Estado de cuenta de la constructora o de la fiduciaria"],["cre","Carta de aprobación o preaprobación del crédito"],["com","Comunicaciones de la constructora","Cartas, correos o mensajes sobre retrasos, precio o pagos"],["pod","Poder notarial","Si otra persona gestiona la compra"],["fic","Ficha o folleto del proyecto","Con plano y características"]]),
]
DOCL_js="const DOCL = [\n"+",\n".join(" {g:%s, items:%s}"%(J(g),J(it)) for g,it in DOCL)+"\n];\n"
NSEC=len(SEC)+1
UIX={
 "brand":"Perfil profesional y financiero","start":"Empezar",
 "introH":"Tu perfil profesional y financiero",
 "introPs":["Querido Danny:","Gracias por tu confianza. Me alegra mucho que quieras ordenar y planificar tu futuro, y que podamos hablarlo todo con transparencia.",
  "Sé que ahora mismo hay cosas que te preocupan y que no estás en tu mejor momento. Por eso empezamos justo por ahí: lo primero que te pregunto es qué te preocupa. Cuando todo está escrito y a la vista, los problemas se hacen más pequeños y aparecen las soluciones."],
 "genH":"Un cuestionario general",
 "genPs":["Este cuestionario lo he preparado yo, pero es un formulario general, igual para cualquier persona. No está hecho a tu medida.",
  "Por eso vas a encontrar preguntas que quizá no encajen contigo, que te parezcan fuera de lugar o cuya respuesta ya conozco. No te lo tomes como algo personal: respóndelas igualmente o déjalas en blanco."],
 "partial":"Guardar o enviar lo que llevo","cont":"Seguir respondiendo",
 "partH":"Tu avance está a salvo",
 "partPs":["No hace falta terminarlo todo hoy. Lo que ya has respondido tiene mucho valor.",
  "Puedes guardar o enviarme lo que llevas y continuar otro día: tus respuestas siguen aquí, en tu móvil."],
 "whyH":"¿Por qué tantas preguntas?",
 "whyPs":["Para aconsejarte bien necesito el cuadro completo: tu trabajo, tu permiso, tu dinero y tu vivienda en Colombia. Un médico no receta sin un diagnóstico, y aquí pasa lo mismo. Cuanto más exactas sean tus respuestas, mejor será el plan.",
  "Las preguntas son directas y neutras, como en el formulario de una consulta médica. No es frialdad: así es más fácil responder con precisión. Aquí nadie juzga."],
 "intro":["Hay %d partes. No tienes que hacerlo de una vez: ve por etapas, a tu ritmo. Al final de cada parte puedes guardar o enviarme lo que llevas."%NSEC,
  "En total son entre 45 y 60 minutos. El orden va de lo más urgente a lo menos: primero tus preocupaciones, después el dinero y la vivienda, y al final el trabajo.",
  "Si no sabes un dato, déjalo en blanco o escribe «no lo sé». Saber qué falta también es información.",
  "Ten a mano tu TIE, el contrato de la vivienda de Colombia y el plan de pagos.",
  "Tus respuestas se quedan en tu móvil. Solo las veo yo, y solo cuando tú me las envíes."],
 "sign":"Un abrazo, Christian",
 "doneH":"¡Lo has conseguido!",
 "donePs":["Acabas de hacer algo que mucha gente evita durante años: mirar tu situación de frente. Eso ya es un paso grande.",
  "Con esto puedo prepararte un plan claro para tu trabajo, tu permiso, tu dinero y tu vivienda. No tienes que resolverlo todo a la vez ni hacerlo solo: lo vemos juntos, paso a paso.",
  "Gracias por tu confianza. Un abrazo, Christian."],
 "docsP":"Lista de documentos útiles para el análisis. Marque los que tiene y, si lo desea, añada una foto o un PDF de cada uno. Los documentos se quedan en su móvil y se guardan junto con las respuestas.",
 "expL":"Fecha de caducidad de la TIE","expH":"Tal como figura en la tarjeta",
 "otherP":"Si dispone de otro documento relevante que no está en la lista, escriba su nombre y añádalo.",
 "saveP0":"Se guarda un archivo de texto (.md) con tus respuestas.",
}
s=src
def rep(a,b,cnt=1):
    global s
    assert s.count(a)==cnt,(s.count(a),a[:70]); s=s.replace(a,b)
def cut(a,b,new):
    global s
    i=s.index(a); j=s.index(b,i); s=s[:i]+new+s[j:]
rep('<title>Berufliches Interview Barcelona</title>','<title>Perfil profesional y financiero</title>\n<meta name="robots" content="noindex, nofollow">')
cut('const O = {','const S = [',O_js)
cut('const S = [','const LI = ',S_js)
rep('const LI = {de:0,es:1,en:2};','const LI = {de:0,es:1,en:2};\nObject.assign(UI.es, '+J(UIX)+');')
rep('const ON_SITE = /\\/entrevista\\/(index\\.html)?$/.test(location.pathname);','const ON_SITE = false;')
rep('const KEY = "interview-bcn-v1";','const KEY = "perfil-mad-v1";')
cut('const DOCL = [','let docs = [];',DOCL_js)
rep('''  main.append(el("h1", null, t.introH), el("p", "lead", t.introP));
  const ul = el("ul", "steps"); t.intro.forEach(x => ul.append(el("li", null, x)));
  const box = el("div", "q"); box.append(ul); main.append(box);
''','''  main.append(el("h1", null, t.introH));
  t.introPs.forEach(x => main.append(el("p", "warm", x)));
  const gen = el("div", "q"); gen.append(el("div", "main", t.genH)); t.genPs.forEach(x => gen.append(el("p", "whyp", x))); main.append(gen);
  const why = el("div", "q"); why.append(el("div", "main", t.whyH)); t.whyPs.forEach(x => why.append(el("p", "whyp", x))); main.append(why);
  const ul = el("ul", "steps"); t.intro.forEach(x => ul.append(el("li", null, x)));
  const box = el("div", "q"); box.append(ul); main.append(box);
  main.append(el("p", "warm sign", t.sign));
''')
rep('''  main.append(el("h1", null, t.doneH));
''','''  main.append(el("h1", null, st.ret ? t.partH : t.doneH));
  (st.ret ? t.partPs : t.donePs).forEach(x => main.append(el("p", "warm", x)));
''')
rep('''  else renderSection(main, S[st.step - 1], t);
''','''  else renderSection(main, S[st.step - 1], t);
  if(st.step >= 1 && st.step <= DOCS){ const pb = el("button", "btn", t.partial); pb.type = "button"; pb.id = "partial"; pb.style.cssText = "width:100%;margin-top:20px";
    pb.addEventListener("click", () => { st.ret = st.step; st.step = LAST; persist(); render(); window.scrollTo(0, 0); }); main.append(pb); }
''')
rep('''$("back").textContent = st.step === LAST ? t.edit : t.back;''','''$("back").textContent = st.step === LAST ? (st.ret ? t.cont : t.edit) : t.back;
  const goOn = st.step === LAST && !!st.ret; $("back").classList.toggle("wa", goOn); $("back").style.flex = goOn ? "1" : "";''')
rep('''function go(d){ st.step = Math.max(0, Math.min(LAST, st.step + d)); persist(); render(); window.scrollTo(0, 0); }''','''function go(d){
  if(st.step === LAST && d < 0 && st.ret){ st.step = st.ret; st.ret = null; }
  else { if(d > 0) st.ret = null; st.step = Math.max(0, Math.min(LAST, st.step + d)); }
  persist(); render(); window.scrollTo(0, 0);
}''')
rep('''    if(gi === 1) main.append(el("p", "lead", "Estos papeles te ayudan a renovar tu permiso. No pasa nada si todavía no los tienes: al final te explicamos el plan paso a paso."));
''','')
rep('''"**Permiso de residencia válido hasta**  ", exp || "—", "", "**Base del permiso**  ", "Regularización extraordinaria (renovación pendiente)", "", ...dl);''','''"**Fecha de caducidad de la TIE**  ", exp || "—", "", ...dl);''')
rep('L.push("# Entrevista profesional y perfil de competencias", "");','L.push("# Perfil profesional y financiero", "");')
rep('base para el currículum, el análisis de potencial y el plan de formación','base para el asesoramiento profesional y financiero')
rep('return "entrevista-" + (slug || "perfil")','return "perfil-" + (slug || "respuestas")')
rep('z.file("entrevista.md", md)','z.file("perfil.md", md)')
rep('title: "Entrevista profesional"}','title: "Perfil profesional y financiero"}')
rep('  renderPlan(main);\n','')
rep('.card{background:var(--surface)','.warm{font-size:18px;margin:0 0 14px}\n.warm.sign{margin-top:18px;font-weight:600}\n.whyp{margin:0 0 10px;color:var(--muted)}\n.whyp:last-child{margin-bottom:0}\n.card{background:var(--surface)')
rep('Math.round(Math.min(st.step, DOCS) / DOCS * 100)','Math.round(Math.min(st.step === LAST && st.ret ? st.ret - 1 : st.step, DOCS) / DOCS * 100)')
assert 'Barcelona' not in s[s.index('const S = ['):s.index('const LI = ')]
open('/home/user/interview/perfil/index.html','w',encoding='utf-8').write(s)
print('questions',n,'sections',len(SEC))
