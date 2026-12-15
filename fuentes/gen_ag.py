from PIL import Image, ImageFilter
import base64, io
U='/root/.claude/uploads/1d9e968f-6e3a-58b7-8acb-79e306cec8d0/'
a=Image.open(U+'64fc60c9-image.png').convert('RGB'); b=Image.open(U+'a8819410-image.png').convert('RGB')
crops={'hogar':(a,(4,962,152,1094)),'oficina':(a,(208,962,324,1090)),'obra':(a,(378,962,484,1090)),'cristal':(a,(530,960,658,1090)),
 'piso':(a,(708,962,864,1094)),'logo':(a,(36,682,240,872)),'bcn':(a,(700,792,864,866)),'suite':(b,(662,440,864,1000))}
IMG={}
for k,(im,box) in crops.items():
    c=im.crop(box); f=2 if k=='logo' else 3
    c=c.resize((c.width*f,c.height*f),Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2,percent=60))
    buf=io.BytesIO(); c.save(buf,'JPEG',quality=82); IMG[k]='data:image/jpeg;base64,'+base64.b64encode(buf.getvalue()).decode()

SERV=[('hogar','Limpieza de hogares','Limpieza regular u ocasional de tu vivienda, con un plan adaptado a tu casa.',['Semanal, quincenal o puntual','Cocina y baños a fondo','Siempre la misma persona de referencia'],'Salón luminoso y ordenado'),
('oficina','Oficinas y empresas','Espacios de trabajo limpios cada día, fuera de tu horario de actividad.',['Oficinas, locales y comunidades','Frecuencia a medida','Un único interlocutor'],'Oficina diáfana con mesas de trabajo'),
('obra','Finales de obra','Dejamos el espacio listo para entrar a vivir o abrir después de una reforma.',['Polvo, restos de pintura y yeso','Suelos, carpintería y sanitarios','Maquinaria propia'],'Estancia recién reformada con escalera y cubos'),
('cristal','Cristales y fachadas','Ventanales, escaparates y fachadas acristaladas, por dentro y por fuera.',['Sin marcas ni cercos','Marcos y persianas','Servicio puntual o periódico'],'Operario de A.&G. limpiando una fachada de cristal'),
('piso','Pisos turísticos','Limpieza completa entre huéspedes, coordinada con tus horarios de salida y entrada.',['Ropa de cama y toallas','Reposición de consumibles','Check-in preparado y aviso de incidencias'],'Dormitorio preparado para huéspedes')]
def tiles():
    return ''.join(f'<a class="tile" href="#servicios"><img src="{IMG[k]}" alt="{alt}"><span>{t}</span></a>' for k,t,d,l,alt in SERV)
def svc():
    h=''
    for i,(k,t,d,l,alt) in enumerate(SERV):
        h+=f'<article class="svc"><img src="{IMG[k]}" alt="{alt}"><div><p class="num">0{i+1}</p><h3>{t}</h3><p>{d}</p><ul>{"".join("<li>%s</li>"%x for x in l)}</ul><a class="more" href="#reservar">Pedir presupuesto</a></div></article>'
    return h
def quote(q,who,cls=''):
    return f'<figure class="quote {cls}"><span class="tag">Ejemplo</span><div class="stars" aria-label="5 de 5">★★★★★</div><blockquote>{q}</blockquote><figcaption>{who}</figcaption></figure>'
Q=[('«Desde que trabajan con nosotros, las reseñas ya no mencionan la limpieza más que para felicitarnos.»','Propietaria de dos apartamentos · Eixample'),
('«Limpian la oficina a primera hora y ni nos enteramos. Llevamos meses sin una sola queja.»','Responsable de oficina · Sant Martí'),
('«Después de la reforma el piso era un desastre. En un día lo dejaron listo para entrar a vivir.»','Particular · Gràcia'),
('«Los cristales del local nunca habían estado así. Vienen cada mes y no tengo que recordárselo.»','Comerciante · Sants'),
('«Les dejé las llaves con total tranquilidad. Siempre avisan cuando terminan.»','Propietario · Poblenou'),
('«Serios y amables. Mi madre está encantada con la persona que va a su casa cada semana.»','Particular · Horta')]
VAL=[('Puntualidad','Llegamos cuando decimos y entregamos a tiempo.'),('Detalle','Baños que brillan, cocina revisada, cristales sin marcas.'),('Confianza','Custodia responsable de llaves y códigos, y aviso inmediato de cualquier incidencia.'),('Cercanía','Hablas siempre con una persona, por teléfono o por WhatsApp.')]
vals=''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a,b in VAL)
NAV=[('inicio','Inicio'),('servicios','Servicios'),('nosotros','Quiénes somos'),('opiniones','Opiniones'),('empleo','Trabaja con nosotros'),('contacto','Contacto')]
nav=''.join(f'<a href="#{k}" data-nav="{k}">{t}</a>' for k,t in NAV)
def head(eyebrow,title,lead,img='bcn'):
    return f'<div class="phead"><img src="{IMG[img]}" alt="" aria-hidden="true"><div class="wrap"><p class="eyebrow">{eyebrow}</p><h1>{title}</h1><p class="lead">{lead}</p></div></div>'
cta='<div class="band"><div class="wrap"><div><h2>¿Hablamos de tu espacio?</h2><p>Presupuesto cerrado y sin compromiso, el mismo día.</p></div><div class="cta"><a class="btn gold" href="#reservar">Reservar una limpieza</a><a class="btn ghost" href="https://wa.me/34667568600" target="_blank" rel="noopener">WhatsApp 667 568 600</a></div></div></div>'

CSS=open('ag.css',encoding='utf-8').read()
JS=open('ag.js',encoding='utf-8').read()
html=f'''<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>A.&G. Limpieza Profesional · maqueta web</title>
<meta name="claude:search" content="Maqueta de una web para una empresa de limpieza profesional en Barcelona. Tiene páginas de inicio, servicios, quiénes somos, opiniones, reserva, empleo, contacto, aviso legal y privacidad, con formularios de ejemplo que no envían datos. Diseño en azules profundos con fotos y texto en español.">
<meta name="robots" content="noindex, nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@500;600;700&family=Figtree:wght@400;500;600;700&display=swap" rel="stylesheet">
<style>{CSS}</style>
</head>
<body>
<div class="mock">Maqueta de diseño · los formularios no envían datos; las opiniones y los datos legales son ejemplos</div>
<header class="nav"><div class="wrap">
  <a class="logo" href="#inicio"><img src="{IMG['logo']}" alt=""><span><b>A.&amp;G.</b><small>Limpieza profesional</small></span></a>
  <nav id="menu" aria-label="Principal">{nav}<a class="btn gold" href="#reservar" data-nav="reservar">Reservar</a></nav>
  <div class="langs" role="group" aria-label="Idioma"><button type="button" aria-pressed="true" lang="es" title="Español">ES</button><button type="button" aria-pressed="false" lang="ca" title="Català">CA</button><button type="button" aria-pressed="false" lang="en" title="English">EN</button></div>
  <button id="burger" type="button" aria-label="Abrir menú" aria-expanded="false" aria-controls="menu"><i></i><i></i><i></i></button>
</div></header>
<a class="promo" href="#oferta" id="promo"><b>Oferta para nuevos clientes</b> 4 horas de limpieza por 50 € <span>Ver oferta →</span></a>

<main>
<div class="page" id="p-inicio">
  <div class="hero"><div class="wrap">
    <div>
      <p class="eyebrow">Barcelona · toda la ciudad y alrededores</p>
      <h1>Limpieza profesional <em>en profundidad</em></h1>
      <p class="lead">Hogares, oficinas, finales de obra, cristales y pisos turísticos. Un solo equipo para dejar cada espacio impecable.</p>
      <div class="cta"><a class="btn gold" href="#reservar">Pedir una limpieza</a><a class="btn ghost" href="#servicios">Ver servicios</a></div>
      <ul class="trio"><li>Calidad</li><li>Confianza</li><li>Resultados</li></ul>
    </div>
    <div class="collage" aria-hidden="true"><img class="c1" src="{IMG['cristal']}" alt=""><img class="c2" src="{IMG['hogar']}" alt=""><img class="c3" src="{IMG['piso']}" alt=""></div>
  </div></div>
  <div class="wrap"><a class="teaser" href="#oferta"><div><p class="eyebrow">Oferta para nuevos clientes</p><h2>Un clic y estamos en tu casa</h2><p>Cuatro horas de limpieza por 50 €. Y después hablamos de cómo seguir.</p></div><div class="tp"><b>50 €</b><span>4 horas</span></div><span class="btn gold">Ver la oferta</span></a>
  <a class="teaser t2" href="#expres"><div><p class="eyebrow">Servicio exprés</p><h2>¿Invitados en 5 horas?</h2><p>Si hoy tenemos hueco, vamos y dejamos lista la casa.</p></div><p class="avail dark"><i></i>Hoy disponible</p><span class="btn gold">Reservar para hoy</span></a></div>
  <section><div class="wrap">
    <div class="head"><p class="eyebrow">Qué hacemos</p><h2>Cinco servicios, un mismo nivel de exigencia</h2></div>
    <div class="tiles">{tiles()}</div>
  </div></section>
  <section class="alt"><div class="wrap two">
    <div class="head m0"><p class="eyebrow">Cómo trabajamos</p><h2>Tu espacio limpio, tu vida en armonía</h2><p class="lead">Sea una vivienda, una oficina o un piso turístico, el proceso es siempre igual de sencillo.</p><a class="more" href="#nosotros">Conoce al equipo</a></div>
    <ol class="steps"><li><b>Nos cuentas qué necesitas</b><span>Qué espacio es, qué tamaño tiene y para cuándo.</span></li><li><b>Presupuesto cerrado</b><span>El mismo día, por WhatsApp o por correo.</span></li><li><b>Limpiamos</b><span>Con nuestro equipo, productos y maquinaria.</span></li><li><b>Revisamos el resultado</b><span>Contigo, o te lo confirmamos con fotos.</span></li></ol>
  </div></section>
  <section><div class="wrap two">
    {quote(*Q[0],'big')}
    <div class="head m0"><p class="eyebrow">Opiniones</p><h2>Espacios limpios, clientes tranquilos</h2><p class="lead">Lo que más nos importa es que vuelvas a llamarnos.</p><a class="more" href="#opiniones">Leer más opiniones</a></div>
  </div></section>
  {cta}
</div>

<div class="page" id="p-expres" hidden>
  <div class="offer"><div class="wrap">
    <div>
      <p class="eyebrow">Servicio exprés · hoy mismo</p>
      <h1>Invitados en 5 horas y la casa patas arriba</h1>
      <p class="lead">Tranquilo. Si hoy tenemos hueco, vamos y dejamos lista la parte de la casa que van a ver tus invitados.</p>
      <p class="avail" role="status"><i></i>Hoy disponible</p>
      <ul class="trio col"><li>Entrada, salón, cocina y baño</li><li>De 2 a 3 horas de trabajo</li><li>Respuesta en 15 minutos</li><li>Precio cerrado antes de empezar</li></ul>
    </div>
    <div class="formbox"><form data-mock aria-label="Reservar el servicio exprés">
      <h2>Reserva para hoy</h2>
      <label>Dirección<input type="text" autocomplete="street-address" placeholder="Calle, número, piso · Barcelona"></label>
      <label>Teléfono o WhatsApp<input type="tel" autocomplete="tel" placeholder="600 000 000"></label>
      <label>¿A qué hora llegan tus invitados?<input type="time" value="20:00" step="1800"></label>
      <button class="btn gold big" type="submit">Comprobar hueco y reservar</button>
      <p class="note">Solo aceptamos el encargo si podemos llegar a tiempo. Te lo confirmamos por WhatsApp.</p>
      <p class="done" hidden role="status">Hoy hay hueco y llegamos a tiempo a tu dirección. En la web definitiva, aquí recibirías la confirmación por WhatsApp en 15 minutos.</p></form></div>
  </div></div>
  <section><div class="wrap">
    <div class="head"><p class="eyebrow">Qué incluye</p><h2>Lo que se ve, impecable. Lo demás, otro día.</h2></div>
    <div class="grid3 how">
      <div class="card"><h3>Lo que hacemos</h3><p>Recoger y ordenar, suelos, cocina, baño, polvo y basura en las zonas que usan tus invitados.</p></div>
      <div class="card"><h3>Lo que no entra</h3><p>Limpieza a fondo, cristales, armarios por dentro y terrazas. Para eso, te preparamos otro día con calma.</p></div>
      <div class="card"><h3>Cuándo está disponible</h3><p>Cuando alguien del equipo está libre y puede llegar a tu dirección a tiempo. Los clientes con cita fija siempre van primero.</p></div>
    </div>
    <p class="mocknote">Maqueta: la disponibilidad aparece siempre como «Hoy disponible». En la web real la calcula la aplicación de gestión: comprueba quién del equipo está libre y cuánto tarda en llegar desde donde está hasta tu dirección.</p>
  </div></section>
  {cta}
</div>

<div class="page" id="p-oferta" hidden>
  <div class="offer"><div class="wrap">
    <div>
      <p class="eyebrow">Oferta para nuevos clientes</p>
      <h1>Un clic y estamos en tu casa</h1>
      <p class="lead">Pruébanos sin compromiso: cuatro horas de limpieza profesional por un precio cerrado. Y después hablamos de cómo seguir.</p>
      <div class="pricerow"><div class="price" aria-label="4 horas por 50 euros"><b>50 €</b><span>4 horas</span></div>
        <ul class="trio col"><li>Precio cerrado, sin sorpresas</li><li>Productos incluidos</li><li>Sin permanencia</li></ul></div>
    </div>
    <div class="formbox"><form data-mock aria-label="Reservar la oferta">
      <h2>Reserva tus 4 horas</h2>
      <label>Dirección<input type="text" autocomplete="street-address" placeholder="Calle, número, piso · Barcelona"></label>
      <label>Correo electrónico<input type="email" autocomplete="email" placeholder="tu@correo.com"></label>
      <div class="row"><label>Fecha<input type="date"></label><label>Hora<input type="time" value="09:00" step="1800"></label></div>
      <button class="btn gold big" type="submit">Enviar</button>
      <p class="note">Te confirmamos la cita por correo el mismo día. Pagas al terminar.</p>
      <p class="done" hidden role="status">¡Hecho! En la web definitiva, aquí recibirías la confirmación de tu cita por correo.</p></form></div>
  </div></div>
  <section><div class="wrap">
    <div class="head"><p class="eyebrow">Así de fácil</p><h2>Primero limpiamos. Después hablamos.</h2></div>
    <div class="grid3 how">
      <div><b>1</b><h3>Un clic</h3><p>Dirección, correo, fecha y hora. Enviar. Nada más.</p></div>
      <div><b>2</b><h3>Cuatro horas en tu casa</h3><p>Venimos con todo lo necesario y limpiamos lo que más te importa. Pagas 50 €.</p></div>
      <div><b>3</b><h3>Y después hablamos</h3><p>Si te ha gustado, vemos juntos cómo seguir: cada semana, cada quince días o cuando lo necesites. Si no, no pasa nada.</p></div>
    </div>
    <ul class="cond"><li>Para nuevos clientes, una vez por domicilio.</li><li>Barcelona ciudad y alrededores.</li><li>Sin compromiso de continuidad.</li></ul>
    <p class="note" style="margin-top:8px">Condiciones de ejemplo para la maqueta.</p>
  </div></section>
</div>

<div class="page" id="p-servicios" hidden>
  {head('Servicios','Qué podemos hacer por ti','Cinco especialidades para viviendas, empresas y alojamientos de Barcelona.','cristal')}
  <section><div class="wrap"><div class="svcs">{svc()}</div>
    <div class="incl"><span>Productos y maquinaria incluidos</span><span>Desinfección</span><span>Gestión de lavandería</span><span>Fotos al terminar</span><span>Presupuesto cerrado</span></div>
    <div class="other"><div><h3>¿Necesitas otra cosa?</h3><p>Mudanzas, limpiezas de choque o un espacio especial: cuéntanoslo y lo valoramos.</p></div><a class="btn" href="#contacto">Consultar</a></div>
  </div></section>
  {cta}
</div>

<div class="page" id="p-nosotros" hidden>
  {head('Quiénes somos','Un equipo de Barcelona que cuida cada espacio como si fuera suyo','Calidad, confianza y resultados: así entendemos nuestro trabajo.')}
  <section><div class="wrap two">
    <div class="prose"><p>A.&amp;G. Limpieza Profesional ofrece a particulares, empresas y propietarios de pisos turísticos un servicio de limpieza serio y constante.</p>
      <p>Un espacio limpio se nota nada más entrar: en casa, en la oficina o cuando llega un huésped. Por eso trabajamos con protocolos claros, siempre con las mismas personas de referencia y con una comunicación directa: sabes quién va y cuándo está terminado.</p>
      <p>Trabajamos en toda Barcelona y en los municipios de alrededor.</p></div>
    <img class="photo" src="{IMG['suite']}" alt="Dormitorio preparado con un cartel de bienvenida">
  </div></section>
  <section class="alt"><div class="wrap two"><div class="head m0"><p class="eyebrow">Nuestros valores</p><h2>Cuatro cosas que no negociamos</h2></div><div class="values">{vals}</div></div></section>
  {cta}
</div>

<div class="page" id="p-opiniones" hidden>
  {head('Opiniones','Lo que dicen nuestros clientes','Particulares, empresas y propietarios de pisos turísticos.','hogar')}
  <section><div class="wrap"><div class="grid3">{''.join(quote(*q) for q in Q)}</div></div></section>
  <section class="alt"><div class="wrap two">
    <div class="head m0"><p class="eyebrow">Tu opinión</p><h2>¿Ya eres cliente? Cuéntanos qué tal</h2><p class="lead">Tu opinión nos ayuda a mejorar y ayuda a otros clientes a decidirse. La publicamos solo con tu permiso.</p></div>
    <div class="formbox"><form data-mock aria-label="Dejar una opinión">
      <div><span class="lbl">Tu valoración</span><div class="rate" id="rate" role="group" aria-label="Valoración de 1 a 5"><button type="button" aria-label="1 estrella">★</button><button type="button" aria-label="2 estrellas">★</button><button type="button" aria-label="3 estrellas">★</button><button type="button" aria-label="4 estrellas">★</button><button type="button" aria-label="5 estrellas">★</button></div></div>
      <label>Servicio<select><option>Hogar</option><option>Oficina o empresa</option><option>Final de obra</option><option>Cristales y fachadas</option><option>Piso turístico</option></select></label>
      <label>Tu opinión<textarea placeholder="¿Cómo fue el servicio?"></textarea></label>
      <div class="row"><label>Nombre<input type="text" autocomplete="name"></label><label>Barrio o zona<input type="text"></label></div>
      <button class="btn primary" type="submit">Enviar opinión</button>
      <p class="done" hidden role="status">Gracias. En la web definitiva, tu opinión se enviaría aquí.</p></form></div>
  </div></section>
</div>

<div class="page" id="p-reservar" hidden>
  {head('Reservar','Pide tu limpieza en dos minutos','Cuéntanos qué necesitas y te confirmamos disponibilidad y presupuesto el mismo día.','piso')}
  <section><div class="wrap two">
    <div><ol class="steps"><li><b>Envía la solicitud</b><span>Tipo de servicio, tamaño del espacio y fecha.</span></li><li><b>Recibe el presupuesto</b><span>Cerrado y sin sorpresas, por WhatsApp o correo.</span></li><li><b>Nos encargamos</b><span>Te avisamos cuando está todo listo.</span></li></ol>
      <p class="note" style="margin-top:22px">¿Prefieres hablar? WhatsApp 667 568 600 o reservas@limpiezaprofesional.eu</p></div>
    <div class="formbox"><form data-mock aria-label="Solicitud de reserva">
      <fieldset><legend>Servicio</legend><div class="chips"><label><input type="radio" name="srv" checked><span>Hogar</span></label><label><input type="radio" name="srv"><span>Oficina o empresa</span></label><label><input type="radio" name="srv"><span>Final de obra</span></label><label><input type="radio" name="srv"><span>Cristales y fachadas</span></label><label><input type="radio" name="srv"><span>Piso turístico</span></label></div></fieldset>
      <div class="row"><label>Superficie aproximada<select><option>Hasta 50 m²</option><option selected>50–90 m²</option><option>90–150 m²</option><option>Más de 150 m²</option></select></label><label>Baños<select><option selected>1</option><option>2</option><option>3 o más</option></select></label></div>
      <div class="row"><label>Fecha<input type="date"></label><label>Franja horaria<select><option>Mañana (8–12 h)</option><option selected>Mediodía (11–16 h)</option><option>Tarde (15–20 h)</option></select></label></div>
      <fieldset><legend>Frecuencia</legend><div class="chips"><label><input type="radio" name="frq" checked><span>Una sola vez</span></label><label><input type="radio" name="frq"><span>Semanal</span></label><label><input type="radio" name="frq"><span>Quincenal</span></label><label><input type="radio" name="frq"><span>Cada cambio de huésped</span></label></div></fieldset>
      <fieldset><legend>Extras</legend><div class="chips"><label><input type="checkbox"><span>Lavandería</span></label><label><input type="checkbox"><span>Reposición de consumibles</span></label><label><input type="checkbox"><span>Cristales</span></label><label><input type="checkbox"><span>Entrega de llaves</span></label></div></fieldset>
      <label>Dirección o barrio<input type="text" placeholder="Por ejemplo: Carrer de València, Eixample" autocomplete="street-address"></label>
      <div class="row"><label>Nombre<input type="text" autocomplete="name"></label><label>Teléfono<input type="tel" autocomplete="tel"></label></div>
      <label>Comentarios<textarea placeholder="Acceso, mascotas, algo que debamos saber"></textarea></label>
      <label class="check"><input type="checkbox"><span>He leído la <a href="#privacidad">política de privacidad</a>.</span></label>
      <button class="btn primary" type="submit">Solicitar presupuesto</button>
      <p class="done" hidden role="status">Solicitud recibida. En la web definitiva, aquí llegaría tu petición y recibirías la confirmación.</p></form></div>
  </div></section>
</div>

<div class="page" id="p-empleo" hidden>
  {head('Trabaja con nosotros','Buscamos personas serias, puntuales y con buen ojo para el detalle','Si tienes experiencia en limpieza de hogares, oficinas o pisos turísticos, queremos conocerte.','oficina')}
  <section><div class="wrap two">
    <div><div class="head"><p class="eyebrow">Lo que ofrecemos</p><h2>Un equipo que te respeta</h2></div>
      <div class="values"><div><b>Contrato</b><span>Alta en la Seguridad Social desde el primer día.</span></div><div><b>Horarios</b><span>Turnos organizados con antelación.</span></div><div><b>Formación</b><span>Te enseñamos nuestros protocolos y trabajas acompañado al principio.</span></div><div><b>Material</b><span>Productos y equipo a cargo de la empresa.</span></div></div>
      <p class="note" style="margin-top:22px">También puedes escribir a empleo@limpiezaprofesional.eu</p></div>
    <div class="formbox"><form data-mock aria-label="Candidatura">
      <div class="row"><label>Nombre y apellidos<input type="text" autocomplete="name"></label><label>Teléfono<input type="tel" autocomplete="tel"></label></div>
      <label>Zona donde vives<input type="text" placeholder="Barrio o municipio"></label>
      <fieldset><legend>Experiencia</legend><div class="chips"><label><input type="radio" name="exp"><span>Menos de 1 año</span></label><label><input type="radio" name="exp" checked><span>De 1 a 3 años</span></label><label><input type="radio" name="exp"><span>Más de 3 años</span></label></div></fieldset>
      <fieldset><legend>Disponibilidad</legend><div class="chips"><label><input type="checkbox" checked><span>Entre semana</span></label><label><input type="checkbox"><span>Fines de semana</span></label><label><input type="checkbox"><span>Festivos</span></label></div></fieldset>
      <label>Permiso de trabajo en España<select><option>Sí</option><option>En trámite</option></select></label>
      <label>Currículum (PDF)<input type="file" accept="application/pdf"></label>
      <label>Cuéntanos algo de ti<textarea placeholder="Dónde has trabajado, qué se te da bien"></textarea></label>
      <button class="btn primary" type="submit">Enviar candidatura</button>
      <p class="done" hidden role="status">Gracias. En la web definitiva, tu candidatura se enviaría aquí.</p></form></div>
  </div></section>
</div>

<div class="page" id="p-contacto" hidden>
  {head('Contacto','Hablemos de tu espacio','La forma más rápida es WhatsApp. También puedes escribirnos por correo o dejarnos un mensaje.')}
  <section><div class="wrap two">
    <div class="contact">
      <a href="https://wa.me/34667568600" target="_blank" rel="noopener"><small>WhatsApp</small><b>667 568 600</b></a>
      <div><small>Correo</small><b>info@limpiezaprofesional.eu</b></div>
      <div><small>Reservas</small><b>reservas@limpiezaprofesional.eu</b></div>
      <div><small>Zona</small><b>Barcelona ciudad y alrededores</b></div>
      <div><small>Horario</small><b>Lunes a domingo, según reservas</b></div>
    </div>
    <div class="formbox"><form data-mock aria-label="Mensaje de contacto">
      <div class="row"><label>Nombre<input type="text" autocomplete="name"></label><label>Teléfono o correo<input type="text"></label></div>
      <label>Asunto<select><option>Información y presupuesto</option><option>Una reserva existente</option><option>Empleo</option><option>Otro</option></select></label>
      <label>Mensaje<textarea placeholder="¿En qué podemos ayudarte?"></textarea></label>
      <button class="btn primary" type="submit">Enviar mensaje</button>
      <p class="done" hidden role="status">Mensaje recibido. En la web definitiva, aquí se enviaría tu mensaje.</p></form></div>
  </div></section>
</div>

<div class="page" id="p-aviso-legal" hidden>
  {head('Aviso legal','Información legal','Datos identificativos del titular de este sitio web.')}
  <section><div class="wrap legal">
    <p class="warn">Todos los datos de esta página son inventados para la maqueta. Antes de publicar la web hay que sustituirlos por los datos reales de la empresa.</p>
    <h2>Titular del sitio</h2>
    <dl><dt>Denominación</dt><dd>A.&amp;G. Limpieza Profesional, S.L. (ejemplo)</dd><dt>NIF</dt><dd>B-00000000 (ejemplo)</dd><dt>Domicilio</dt><dd>Carrer de l'Exemple, 123, 1.º 2.ª, 08000 Barcelona (ejemplo)</dd><dt>Registro</dt><dd>Registro Mercantil de Barcelona, tomo 00000, folio 000, hoja B-000000 (ejemplo)</dd><dt>Teléfono</dt><dd>667 568 600</dd><dt>Correo</dt><dd>info@limpiezaprofesional.eu</dd></dl>
    <h2>Objeto</h2><p>Este sitio web informa sobre los servicios de limpieza de A.&amp;G. Limpieza Profesional y permite solicitar presupuestos, enviar opiniones y presentar candidaturas de empleo.</p>
    <h2>Condiciones de uso</h2><p>El acceso al sitio es gratuito. La persona usuaria se compromete a hacer un uso adecuado de los contenidos y a no emplearlos para actividades ilícitas. Los presupuestos enviados a través del sitio no tienen carácter vinculante hasta su confirmación por escrito.</p>
    <h2>Propiedad intelectual</h2><p>Los textos, imágenes, logotipos y el diseño de este sitio pertenecen a su titular o se usan con autorización. No se permite su reproducción sin permiso.</p>
    <h2>Responsabilidad</h2><p>El titular procura que la información del sitio sea correcta y esté actualizada, pero no garantiza la ausencia de errores ni la disponibilidad continua del servicio.</p>
    <h2>Legislación aplicable</h2><p>Este aviso legal se rige por la legislación española. Para cualquier controversia serán competentes los juzgados y tribunales de Barcelona, salvo que la normativa de consumo disponga otra cosa.</p>
  </div></section>
</div>

<div class="page" id="p-privacidad" hidden>
  {head('Privacidad','Política de privacidad','Qué datos recogemos y para qué los usamos.')}
  <section><div class="wrap legal">
    <p class="warn">Texto de ejemplo para la maqueta. La versión definitiva debe revisarla un profesional.</p>
    <h2>Responsable</h2><p>A.&amp;G. Limpieza Profesional, S.L. (ejemplo) · privacidad@limpiezaprofesional.eu</p>
    <h2>Qué datos tratamos</h2><p>Los que nos facilitas en los formularios: nombre, teléfono, correo, dirección del servicio y, en las candidaturas, tu currículum.</p>
    <h2>Para qué</h2><p>Para preparar presupuestos, prestar el servicio contratado, responder a tus mensajes y gestionar procesos de selección. No enviamos publicidad sin tu consentimiento.</p>
    <h2>Cuánto tiempo</h2><p>Mientras dure la relación y los plazos legales aplicables. Las candidaturas se conservan un máximo de un año.</p>
    <h2>Tus derechos</h2><p>Puedes solicitar el acceso, la rectificación o la supresión de tus datos, entre otros derechos, escribiendo a privacidad@limpiezaprofesional.eu. También puedes reclamar ante la Agencia Española de Protección de Datos.</p>
    <h2>Cookies</h2><p>Este sitio solo usa las cookies técnicas necesarias para su funcionamiento.</p>
  </div></section>
</div>
</main>

<footer class="site"><div class="wrap">
  <div><a class="logo" href="#inicio"><img src="{IMG['logo']}" alt=""><span><b>A.&amp;G.</b><small>Limpieza profesional</small></span></a><p>Tu espacio limpio, tu vida en armonía.</p></div>
  <div><h4>Servicios</h4><a href="#servicios">Hogares</a><a href="#servicios">Oficinas y empresas</a><a href="#servicios">Finales de obra</a><a href="#servicios">Cristales y fachadas</a><a href="#servicios">Pisos turísticos</a></div>
  <div><h4>Empresa</h4><a href="#nosotros">Quiénes somos</a><a href="#opiniones">Opiniones</a><a href="#empleo">Trabaja con nosotros</a><a href="#reservar">Reservar</a><a href="#oferta">Oferta nuevos clientes</a><a href="#expres">Servicio exprés</a></div>
  <div><h4>Contacto</h4><a href="https://wa.me/34667568600" target="_blank" rel="noopener">WhatsApp 667 568 600</a><span>info@limpiezaprofesional.eu</span><span>Barcelona y alrededores</span></div>
  <div class="base"><span>© A.&amp;G. Limpieza Profesional</span><span><a href="#aviso-legal">Aviso legal</a> · <a href="#privacidad">Privacidad</a></span></div>
</div></footer>
<script>{JS}</script>
</body>
</html>'''
open('/home/user/interview/ag-limpieza/index.html','w',encoding='utf-8').write(html); print(len(html)//1024,'KB')
