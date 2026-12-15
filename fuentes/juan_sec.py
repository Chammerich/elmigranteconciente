O.update({
 'trabesp':["Sí, con contrato","Sí, sin contrato","Las dos cosas","No, todavía no"],
 'ahora':["Sí, con contrato","Sí, sin contrato","No"],
 'tie':["Sí, ya la tengo","No, pero tengo fecha para recogerla","No, y no sé cuándo"],
 'pueblo':["Vivo allí por temporadas","Ya no vivo allí","Nunca viví allí de forma estable","Otra situación"],
 'empadr':["Sí, el alquiler está a mi nombre","Sí, el titular del piso me autoriza","No lo sé","No puedo"],
 'tsi':["Sí, de Cataluña (CatSalut)","Sí, de otra comunidad","No, solo tengo el papel de la Seguridad Social"],
 'empleo':["Sí, en el SOC (Cataluña)","Sí, en otra comunidad","No"],
 'diploma':["Lo tengo aquí conmigo","Está en Colombia y me lo pueden enviar","Tendría que pedir una copia al colegio","No lo sé"],
 'smi':["Sí","Sí, durante un tiempo","No"],
 'pref':["Caja o tienda","Almacén","Me da igual"],
 'pie':["Sí","Con pausas","No"],
 'peso':["Hasta 5 kg","Hasta 10 kg","Hasta 20 kg","Más de 20 kg"],
})
J1="Nombre del sitio, ciudad, país y fechas de inicio y fin (mes y año, aunque sea aproximado)"
SEC=[
("A","Tu experiencia, con fechas",[
 q("t","Nombre y apellidos",i="name"),
 q("a","Auxiliar de logística: ¿dónde y cuándo?",h=J1),
 q("a","Cajero: ¿dónde y cuándo?",h=J1),
 q("a","Mesero y auxiliar de cocina: ¿dónde y cuándo?",h=J1),
 q("a","Decorador de eventos: ¿dónde y cuándo?",h="Igual que antes. Indica también si era una empresa o trabajabas por tu cuenta."),
 q("t","¿Cuál de estos trabajos hiciste en República Dominicana?"),
 q("c","¿Hiciste varios de estos trabajos a la vez?","yn",1,"En el campo de detalles, indica cuáles"),
 q("n","¿A qué edad empezaste a trabajar?"),
 q("t","Programas o sistemas que usaste en almacén y en caja",h="El nombre, si lo recuerdas. Si no, descríbelo."),
 q("t","Máquinas y herramientas que sabes manejar",h="Por ejemplo: transpaleta, lector de códigos, datáfono"),
 q("t","Curso de bartender: centro, año y duración")]),
("B","Trabajo en España",[
 q("c","¿Has trabajado ya en España?","trabesp"),
 q("a","Si es así: ¿dónde, de qué y cuánto tiempo?"),
 q("c","¿Estás trabajando ahora?","ahora",1),
 q("a","¿Has tenido entrevistas u ofertas en los últimos meses?",h="Cuéntame cómo fueron")]),
("C","Tus límites físicos",[
 q("a","Dijiste que puedes hacer trabajos duros «con limitaciones». ¿A qué te refieres?",h="Cuenta solo lo que quieras. Sirve para no proponerte trabajos que no te convienen."),
 q("c","Peso que puedes levantar sin problema","peso"),
 q("c","¿Puedes estar de pie toda la jornada?","pie")]),
("D","Tus papeles",[
 q("c","¿Ya recogiste tu tarjeta (TIE)?","tie"),
 q("t","¿En qué municipio vives de verdad ahora?"),
 q("c","Tu relación con el pueblo donde estás empadronado","pueblo",1),
 q("c","¿Podrías empadronarte donde vives ahora?","empadr",1),
 q("c","En tu certificado de empadronamiento pone «Mujer» por error. ¿Has pedido que lo corrijan?","yn"),
 q("c","¿Tienes tarjeta sanitaria?","tsi"),
 q("c","¿Estás inscrito como demandante de empleo?","empleo"),
 q("c","¿Tienes Cl@ve o certificado digital?","ynu",0,"Sirve para hacer trámites por internet, por ejemplo descargar la vida laboral"),
 q("c","¿Has descargado alguna vez tu informe de vida laboral?","yn"),
 q("t","Carné de conducir: categorías y fecha de expedición")]),
("E","Tus estudios",[
 q("t","Bachiller: colegio, ciudad y año"),
 q("c","¿Dónde está tu diploma de bachiller?","diploma"),
 q("c","¿Está apostillado?","ynu")]),
("F","Para afinar la búsqueda",[
 q("c","Si tuvieras que elegir uno para empezar","pref"),
 q("c","Muchos primeros empleos pagan cerca del salario mínimo. ¿Aceptarías empezar así?","smi",0,"Es menos de los 1.500 € que indicaste; después se puede mejorar."),
 q("c","¿Te inscribimos ya en un curso gratuito de catalán?","ymn",0,"En tiendas y cajas de la zona de Barcelona ayuda mucho"),
 q("c","Tiempo a la semana que puedes dedicar a estudiar","horas"),
 q("c","¿Tienes una foto para el currículum?","foto",0,"Fondo claro, buena luz y con camisa. La del árbol de Navidad no cuenta.")]),
("Z","Para terminar",[
 q("a","¿Hay algo que quieras añadir o preguntarme?",i="final")]),
]
DOCL=[
 ("Lo que conviene ir consiguiendo",[["tie","Tarjeta TIE"],["vida","Informe de vida laboral"],["soc","Documento de demandante de empleo"],["con","Contratos y nóminas en España"],["bach","Diploma de bachiller apostillado"],["lab","Certificados laborales de Colombia"],["car","Carné de conducir colombiano"]]),
]
