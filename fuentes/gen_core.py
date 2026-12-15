import html
E=lambda t: html.escape(TR(t))
class S:
    def __init__(s,w,h,label,dy=0): s.w,s.h,s.o,s.label,s.dy=w,h,[],label,dy
    def box(s,x,y,w,h,lines,cls='b',sub=None):
        y+=s.dy
        s.o.append(f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="8"/>')
        if isinstance(lines,str): lines=[lines]
        n=len(lines)+(len(sub) if sub else 0); cy=y+h/2-(n-1)*8
        for i,t in enumerate(lines): s.o.append(f'<text class="t" x="{x+w/2}" y="{cy+i*16+4}" text-anchor="middle">{E(t)}</text>')
        if sub:
            for i,t in enumerate(sub): s.o.append(f'<text class="s" x="{x+w/2}" y="{cy+(len(lines)+i)*16+4}" text-anchor="middle">{E(t)}</text>')
    def txt(s,x,y,t,cls='s',a='middle'):
        y+=s.dy; s.o.append(f'<text class="{cls}" x="{x}" y="{y}" text-anchor="{a}">{E(t)}</text>')
    def arr(s,pts,label=None,lx=None,ly=None,cls='a',both=False):
        pts=[(x,y+s.dy) for x,y in pts]
        if ly is not None: ly+=s.dy
        p=' '.join(f'{x},{y}' for x,y in pts)
        st=' marker-start="url(#ah)"' if both else ''
        s.o.append(f'<polyline class="{cls}" points="{p}" marker-end="url(#ah)"{st}/>')
        if label:
            if lx is None:
                (x1,y1),(x2,y2)=pts[len(pts)//2-1],pts[len(pts)//2]; lx,ly=(x1+x2)/2,(y1+y2)/2-5
            s.o.append(f'<text class="l" x="{lx}" y="{ly}" text-anchor="middle">{E(label)}</text>')
    def out(s):
        return (f'<svg viewBox="0 0 {s.w} {s.h}" role="img" aria-label="{E(s.label)}"><defs><marker id="ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="currentColor"/></marker></defs>'+''.join(s.o)+'</svg>')

# ---------- 1. Struktur ----------
a=S(1120,625,'Drei Oberflächen und die Website greifen auf einen gemeinsamen Kern mit neun Modulen und einen Datenbestand zu')
fe=[('Kunden-Portal',['Web und Handy']),('Mitarbeiter-App',['Handy, auch ohne Netz']),('Management-Konsole',['Web, großer Bildschirm'])]
for i,(t,sub) in enumerate(fe):
    x=120+i*320; a.box(x,20,240,64,t,'f',sub); a.arr([(x+120,84),(x+120,138)],both=True)
a.txt(560,118,'eine Schnittstelle · Rechte je Rolle','l')
a.o.append('<rect class="g" x="40" y="140" width="1040" height="210" rx="12"/>'); a.txt(60,166,'GEMEINSAMER KERN','k','start')
mods=[('Stammdaten',['Kunden, Objekte','Mitarbeitende']),('Angebote',['Anfragen, Preise','Terminwünsche']),('Planung',['Kalender, Teams','Fahrzeiten']),('Durchführung',['Check-in, Fotos','Aufgaben']),('Qualität',['Kontrollen','Reklamationen']),('Nachrichten',['Sprache zu Text','Lesebestätigung']),('Material',['Bestand','Verbrauch']),('Abrechnung',['Stunden','Rechnungen','Zahlung']),('Auswertung',['Kennzahlen','Berichte'])]
for i,(t,sub) in enumerate(mods):
    a.box(50+i*114,186,106,96,t,'f' if t in('Angebote','Auswertung') else 'b',sub)
a.txt(560,316,'Regeln im Hintergrund: Erinnerungen · Konflikterkennung · Eskalation bei offenen Punkten · Protokoll aller Änderungen','s')
a.arr([(560,350),(560,398)],'liest und schreibt',630,378,both=True)
a.o.append('<rect class="g" x="40" y="400" width="700" height="90" rx="12"/>'); a.txt(60,426,'DATENBESTAND','k','start')
for i,t in enumerate(['Kunden','Personal','Einsätze','Checklisten','Material','Rechnungen']):
    a.box(60+i*112,438,104,40,t,'d')
a.o.append('<rect class="g" x="780" y="400" width="300" height="214" rx="12"/>'); a.txt(800,426,'ANBINDUNGEN','k','start')
for i,t in enumerate(['Website: Buchung, Angebot','Karten und Routen (Fahrzeit)','Push, E-Mail, WhatsApp','Buchhaltung (Export)','Zahlungsdienst: Link, QR, Karte']):
    a.box(800,438+i*34,260,28,t,'f' if i==0 else 'd')
a.arr([(910,350),(910,398)],both=True)
a.txt(390,520,'Fotos liegen in einem Dateispeicher, alles andere in einer Datenbank.','s')

# ---------- 2. Datenmodell ----------
m=S(1120,640,'Der Einsatz ist der Mittelpunkt: Er verbindet Objekt, Mitarbeitende, Checkliste, Fotos, Material, Zeiten und Rechnung')
def n(x,y,t,sub=None,cls='b',w=170,h=58): m.box(x,y,w,h,t,cls,sub); return (x,y,w,h)
m.dy=120
AN=n(30,-90,'Anfrage',['Website, Terminwunsch'],'f')
AG=n(280,-90,'Angebot',['Preis, gültig bis, Status'],'f')
K=n(30,40,'Kunde',['Rechnungsadresse, Tarif'])
O=n(30,180,'Objekt',['Wohnung, Büro, Standort'])
B=n(30,320,'Bereich',['Raum, Sonderzone, Foto'])
AU=n(280,180,'Auftrag',['einmalig oder Serie'])
EI=n(530,170,'Einsatz',['Datum, Zeitfenster, Status'],'f',170,78)
MA=n(530,30,'Mitarbeitende',['Qualifikation, Verfügbarkeit'])
ZU=n(780,30,'Zuweisung',['Soll-Zeit, Ist-Zeit, Fahrzeit'])
ST=n(930,140,'Stundenkonto',['je Monat, freigegeben'],w=160)
CL=n(280,340,'Checkliste',['Vorlage je Objekt'])
CP=n(530,340,'Checkpunkt',['erledigt, Foto, Notiz'])
MV=n(780,250,'Materialverbrauch',['Artikel, Menge'],w=160)
QK=n(780,340,'Qualitätsprüfung',['Note, Mängel, Nacharbeit'],w=160)
NA=n(530,440,'Nachricht',['Text, Foto, gelesen um'])
RP=n(780,440,'Rechnungsposition',['Leistung, Material'],w=160)
RE=n(960,340,'Rechnung',['Nummer, Status'],w=140)
A=m.arr
A([(115,-32),(115,40)],'wird Kunde',160,2); A([(200,-61),(280,-61)],'führt zu',240,-70); A([(365,-32),(365,180)],'angenommen',410,80)
A([(115,98),(115,180)],'hat 1…n',150,144); A([(115,238),(115,320)],'hat 1…n',150,284)
A([(200,209),(280,209)],'bestellt für',240,200); A([(450,209),(530,209)],'erzeugt',490,200)
A([(615,88),(615,170)],'',None); A([(700,59),(780,59)],'über',740,50); A([(865,88),(700,190)],'gehört zu',805,128)
A([(950,74),(1010,74),(1010,140)],'bucht in',1050,110)
A([(365,238),(365,340)],'Vorlage',400,294); A([(450,369),(530,369)],'wird zu',490,360); A([(615,340),(615,248)],'im',628,298)
A([(700,215),(740,215),(740,279),(780,279)],'',None); A([(700,235),(725,235),(725,369),(780,369)],'',None)
A([(615,398),(615,440)],'',None); m.txt(672,424,'zu Einsatz oder Objekt','l')
A([(860,308),(860,340)],'',None)
A([(940,469),(1030,469),(1030,398)],'Teil von',1070,440); A([(700,225),(752,225),(752,455),(780,455)],'',None)
A([(1030,340),(1030,300),(1100,300),(1100,-106),(14,-106),(14,69),(30,69)],'geht an Kunde',700,-110)
m.txt(826,205,'verbraucht · geprüft · abgerechnet','l')

# ---------- 3. Datenfluss ----------
f=S(1290,640,'Vom Kundenwunsch bis zur Rechnung: welche Daten zwischen Kunde, Management, Mitarbeitenden und System fließen')
lanes=['Kunde','Management','Mitarbeitende','System']; LH=140; X0=110; CW=166
for i,l in enumerate(lanes):
    y=50+i*LH; f.o.append(f'<rect class="{"ln" if i%2==0 else "ln2"}" x="0" y="{y}" width="1290" height="{LH}"/>'); f.txt(16,y+LH/2+4,l,'k','start')
steps=['1 Anfrage, Angebot','2 Planung','3 Zuteilung','4 Einsatz','5 Kontrolle','6 Stunden','7 Rechnung']
for i,t in enumerate(steps): f.txt(X0+i*CW+CW/2,30,t,'t')
def nb(col,lane,lines,cls='b'):
    x=X0+col*CW+8; y=50+lane*LH+(LH-64)/2; f.box(x,y,CW-16,64,lines,cls); return (x,y,CW-16,64)
def mid(b,side):
    x,y,w,h=b
    return {'r':(x+w,y+h/2),'l':(x,y+h/2),'t':(x+w/2,y),'b':(x+w/2,y+h)}[side]
k1=nb(0,0,['Anfrage (Website):','Adresse, Termin'],'f')
s1=nb(0,3,['Freie Termine für','die Website'],'d')
m1=nb(0,1,['Angebot, Auftrag,','Checkliste anlegen'])
m2=nb(1,1,['Einsatz planen:','Zeit, Team, Material'])
s2=nb(1,3,['Fahrzeit, Konflikte,','Verfügbarkeit'],'d')
k3=nb(2,0,['Terminbestätigung,','wer kommt wann'])
w3=nb(2,2,['Tagesplan, Route,','Aufgaben, Material'])
w4=nb(3,2,['Check-in, Checkliste,','Fotos, Verbrauch'],'f')
k4=nb(3,0,['Live-Status,','Nachrichten'])
s4=nb(3,3,['Zeitstempel, Ort,','Fotos speichern'],'d')
m5=nb(4,1,['Stichprobe, Mängel,','Nacharbeit'])
k5=nb(4,0,['Abnahme, Bewertung,','Reklamation'])
w6=nb(5,2,['Eigene Stunden','prüfen'])
m6=nb(5,1,['Stunden freigeben','(Soll gegen Ist)'])
s6=nb(5,3,['Stundenkonto,','Materialbestand'],'d')
m7=nb(6,1,['Rechnung erstellen','und versenden'],'f')
k7=nb(6,0,['Rechnung, Zahlung,','Leistungsnachweis'])
s7=nb(6,3,['Export Buchhaltung,','Auswertungen'],'d')
F=f.arr
F([mid(k1,'b'),mid(m1,'t')],'Angebot',mid(k1,'b')[0]+34,188,both=True)
F([mid(m1,'b'),mid(s1,'t')],'Kalender',mid(m1,'b')[0]+32,400,both=True)
F([mid(m1,'r'),mid(m2,'l')],'')
F([mid(m2,'b'),mid(s2,'t')],'prüft',mid(m2,'b')[0]+26,330,both=True)
F([mid(m2,'r'),(mid(m2,'r')[0]+8,mid(m2,'r')[1]),(mid(k3,'l')[0]-8,mid(k3,'l')[1]),mid(k3,'l')],'')
F([(mid(m2,'r')[0]+8,mid(m2,'r')[1]),(mid(w3,'l')[0]-8,mid(w3,'l')[1]),mid(w3,'l')],'')
f.txt(mid(k3,'b')[0],188,'Termin','l'); f.txt(mid(w3,'t')[0],330,'Einsatzplan','l')
F([mid(w3,'r'),mid(w4,'l')],'')
F([mid(w4,'b'),mid(s4,'t')],'Daten',mid(w4,'b')[0]+26,470)
F([(mid(w4,'t')[0]-20,mid(w4,'t')[1]),(mid(k4,'b')[0]-20,mid(k4,'b')[1])],'Chat',mid(k4,'b')[0]-44,260,both=True)
F([mid(w4,'r'),(mid(w4,'r')[0]+8,mid(w4,'r')[1]),(mid(m5,'l')[0]-8,mid(m5,'l')[1]),mid(m5,'l')],'')
f.txt(mid(m5,'b')[0],330,'Ergebnis + Fotos','l')
F([mid(m5,'t'),mid(k5,'b')],'Freigabe',mid(m5,'t')[0]+34,188,both=True)
F([mid(s4,'r'),(mid(s6,'l')[0]-8,mid(s4,'r')[1]),mid(s6,'l')],'Ist-Zeiten, Verbrauch',(mid(s4,'r')[0]+mid(s6,'l')[0])/2,mid(s4,'r')[1]-8)
F([mid(s6,'t'),mid(w6,'b')],'',both=True)
F([mid(w6,'t'),mid(m6,'b')],'bestätigt',mid(w6,'t')[0]+34,330)
F([mid(m6,'r'),mid(m7,'l')],'')
F([mid(m7,'t'),mid(k7,'b')],'Rechnung',mid(m7,'t')[0]+34,188)
F([mid(m7,'b'),mid(s7,'t')],'Beleg',mid(m7,'b')[0]+24,400)
f.txt(645,626,'Jeder Schritt schreibt in denselben Einsatz-Datensatz; nichts wird doppelt erfasst.','s')


# ---------- 5. Bedienung ----------
u=S(1120,400,'Die Mitarbeiter-App besteht aus vier Bildschirmen mit je einer großen Taste')
def phone(i,title,draw):
    x=50+i*270
    u.o.append(f'<rect class="b" x="{x}" y="30" width="210" height="330" rx="18"/>')
    u.txt(x+105,58,title,'t')
    u.o.append(f'<line class="a" x1="{x+14}" y1="70" x2="{x+196}" y2="70" opacity=".3"/>')
    draw(x)
    if i<3: u.arr([(x+214,195),(x+266,195)])
def big(x,y,label,h=64): u.box(x+18,y,174,h,label,'f')
def row(x,y,label,mark):
    u.o.append(f'<rect class="d" x="{x+18}" y="{y}" width="174" height="44" rx="8"/>')
    u.o.append(f'<rect class="{"f" if mark else "b"}" x="{x+28}" y="{y+9}" width="26" height="26" rx="6"/>')
    if mark: u.o.append(f'<polyline class="a" style="stroke-width:2.4" points="{x+34},{y+22} {x+40},{y+28} {x+49},{y+16}"/>')
    u.txt(x+64,y+27,label,'t','start')
def p1(x):
    for j,(z,o) in enumerate([('8:00','Calle Mayor 12'),('11:30','Oficina Sants'),('15:00','Obra Gràcia')]):
        u.box(x+18,84+j*62,174,52,[z],'f' if j==0 else 'd',[o])
    u.txt(x+105,300,'nächster Einsatz oben,','s'); u.txt(x+105,316,'antippen öffnet die Route','s')
def p2(x):
    u.txt(x+105,100,'Calle Mayor 12','t'); u.txt(x+105,120,'Schlüssel: Portier · 3. Stock','s')
    u.box(x+18,136,174,56,['Foto: Vorsicht Parkett'],'d')
    big(x,216,'ICH BIN DA',84); u.txt(x+105,326,'Zeit und Ort werden gespeichert','s')
def p3(x):
    for j,(l,mk) in enumerate([('Küche',1),('Bad',1),('Fenster',0),('Boden',0)]): row(x,84+j*52,l,mk)
    big(x,296,'FOTO MACHEN',48)
def p4(x):
    big(x,90,'FERTIG',84)
    u.box(x+18,190,174,44,'Material verbraucht','d'); u.box(x+18,242,174,44,'Problem melden','d'); u.box(x+18,294,174,44,'Sprechen → Text','d')
for i,(t,d_) in enumerate([('1 Heute',p1),('2 Ankommen',p2),('3 Aufgaben',p3),('4 Abschließen',p4)]): phone(i,t,d_)
u.txt(560,386,'Kein Menü, keine Einstellungen. Wer die vier Bildschirme einmal gesehen hat, kann die App bedienen.','s')

REP=[('Auslastung','Sind alle sinnvoll eingeplant?','Geplante gegen geleistete Stunden je Person und Woche'),
('Soll gegen Ist je Objekt','Welche Objekte dauern immer länger als kalkuliert?','Zeitstempel der Einsätze gegen die Zeit im Angebot'),
('Fahrzeitanteil','Wie viel bezahlte Zeit geht auf der Straße verloren?','Fahrzeit geteilt durch Arbeitszeit, je Tour und Tag'),
('Ertrag je Kunde und Objekt','Wo verdienen wir, wo legen wir drauf?','Rechnungsbetrag minus Stunden und Material'),
('Materialverbrauch','Wo wird auffällig viel verbraucht?','Verbrauch je Objekt und je Arbeitsstunde'),
('Pünktlichkeit','Kommen wir im zugesagten Zeitfenster an?','Check-in gegen bestätigten Termin'),
('Qualität','Wo häufen sich Mängel?','Mängel je Einsatz, Reklamationen, Nacharbeit je Team und Objekt'),
('Angebote','Wie viele Anfragen werden zu Aufträgen?','Anfragen, Angebote, Aufträge; Anteil über die Website und das Neukundenangebot'),
('Offene Rechnungen','Wer hat noch nicht bezahlt?','Rechnungen nach Alter und Kunde'),
('Ausfälle','Wie oft müssen wir umplanen?','Absagen von Kunden, Fehltage, Vertretungen'),
('Kundenbindung','Wer bleibt, wer geht?','Wiederkehrende Kunden, beendete Serien')]
rep=''.join(f'<tr><th scope="row">{E(x)}</th><td>{E(y)}</td><td>{E(z)}</td></tr>' for x,y,z in REP)
UX=[('Nur für diesen Betrieb gebaut','Keine allgemeine Software mit hundert Schaltern. Es gibt nur, was ein Reinigungsdienst täglich braucht, in seinen eigenen Wörtern.'),
('Ein Bildschirm, eine Aufgabe','Immer genau eine große Taste für den nächsten Schritt. Keine Menüs, keine Einstellungen für Mitarbeitende.'),
('Baustellentauglich','Große Tasten für nasse Hände und Handschuhe, starker Kontrast für Sonne, läuft auf alten Handys, im Keller ohne Netz.'),
('Bilder und Farben vor Text','Symbole, Fotos vom Objekt und eine Ampel (grün erledigt, gelb offen, rot Problem) statt langer Sätze.'),
('Fotografieren und sprechen statt schreiben','Ein Problem wird mit Foto gemeldet und eingesprochen. Die App macht daraus im Gerät Text, auch ohne Netz, und verschickt nur den Text. Tippen ist nie Pflicht.'),('Gelesen heißt gelesen','Jede Nachricht zeigt, ob sie zugestellt und gelesen wurde, zwischen Kunde, Team und Büro in jeder Richtung.'),
('Eigene Sprache, Vorlesen','Jede Person wählt ihre Sprache; Aufgaben und Hinweise lassen sich vorlesen.'),
('Anmelden ohne Hürde','Einmal per Link oder QR-Code, danach eine kurze PIN. Keine E-Mail-Adresse, kein Passwort nötig.'),
('Fehler sind harmlos','Jede Eingabe lässt sich zurücknehmen, nichts geht verloren, das Büro kann alles korrigieren.'),
('Check-in am Objekt','QR-Code an der Tür oder Standort genügt; kein Suchen in Listen.'),
('Mit dem Team erprobt','Jeder Bildschirm wird mit echten Mitarbeitenden getestet, bevor er eingeführt wird. Was erklärt werden muss, wird vereinfacht.')]
ux=''.join(f'<li><b>{E(x)}</b>{E(y)}</li>' for x,y in UX)

# ---------- Nachrichten ----------
c=S(1120,330,'Eine gesprochene Nachricht wird im Gerät zu Text, verschickt und mit Lesebestätigung quittiert')
NB=[('Sprechen',['Team, Kunde','oder Büro'],'f'),('Spracherkennung',['im Gerät,','ohne Netz'],'f'),('Text prüfen',['vorlesen lassen,','senden'],'b'),('Warteschlange',['sendet, sobald','Netz da ist'],'d'),('Zentrale',['ordnet zu Einsatz','oder Objekt'],'d'),('Empfänger',['Team, Kunde','oder Büro'],'f')]
for i,(t,sub,cl) in enumerate(NB):
    c.box(20+i*180,50,160,80,t,cl,sub)
    if i<5: c.arr([(180+i*180,90),(200+i*180,90)])
c.txt(100,36,'Ton bleibt im Gerät','l'); c.txt(820,36,'nur Text und Fotos werden übertragen','l')
c.arr([(1000,130),(1000,200),(100,200),(100,130)],'Lesebestätigung: zugestellt · gelesen, mit Uhrzeit',550,193)
c.box(380,236,340,60,'Nicht gelesen nach Frist','b',['erst Erinnerung, dann Meldung ans Büro'])
c.arr([(550,200),(550,236)])
c.txt(550,320,'Gilt in jede Richtung: Kunde, Mitarbeitende und Büro sehen bei jeder Nachricht, ob sie angekommen und gelesen ist.','s')

# ---------- Zahlung ----------
z=S(1120,330,'Eine Rechnung wird per Link, QR-Code oder Karte vor Ort bezahlt; die Bestätigung setzt die Rechnung automatisch auf bezahlt')
z.box(20,125,170,70,'Rechnung','b',['Betrag, Nummer'])
for i,(t,sub) in enumerate([('Zahlungslink',['per Nachricht oder E-Mail']),('QR-Code',['auf Rechnung oder Handy']),('Karte vor Ort',['Handy als Kartenleser'])]):
    y=30+i*95; z.box(260,y,190,70,t,'f',sub); z.arr([(190,160),(225,160),(225,y+35),(260,y+35)]); z.arr([(450,y+35),(485,y+35),(485,160),(520,160)])
z.box(520,115,170,90,'Zahlungsdienst','d',['Karte, Bizum,','Apple Pay, Google Pay'])
z.arr([(690,160),(740,160)],'bestätigt',715,152)
z.box(740,125,150,70,'Zahlung','b',['Betrag, Zeit, Beleg'])
for i,(t,sub) in enumerate([('Rechnung: bezahlt',['automatisch']),('Quittung',['an den Kunden']),('Buchhaltung',['Export, offene Posten'])]):
    y=30+i*95; z.box(950,y,150,70,t,'f' if i==0 else 'b',sub); z.arr([(890,160),(920,160),(920,y+35),(950,y+35)])
z.txt(560,318,'Kartendaten berührt die App nie; sie laufen nur über den Zahlungsdienst. Gebühr je Zahlung statt Monatsvertrag.','s')
ROWS=[('Stammdaten','Eigene Objekte, Zugang (Schlüssel, Codes), Ansprechpersonen pflegen','Eigenes Profil, Verfügbarkeit, Abwesenheiten','Kunden mit mehreren Standorten und Wohnungen, Tarife, Mitarbeitende, Qualifikationen'),
('Angebote','Anfrage über die Website oder das Portal, Angebot ansehen, annehmen oder ablehnen','—','Anfragen sammeln, Angebot aus Preisliste und Objektgröße, Varianten, Gültigkeit, Nachfassen, Umwandlung in Auftrag'),
('Termine und Website','Freie Termine sehen, Wunschtermin buchen, Bestätigung und Erinnerung erhalten','Bestätigte Termine erscheinen im eigenen Plan','Freie Zeitfenster für die Website freigeben, Terminwünsche bestätigen oder Alternativen vorschlagen, Neukundenangebot steuern'),
('Expressdienst','Gibt auf der Website die Adresse ein, sieht sofort, ob heute jemand rechtzeitig kommen kann, und bucht','Erhält den Eileinsatz sofort als Nachricht und bestätigt ihn','Die App berechnet die Verfügbarkeit selbst: sie prüft, wer vom Personal frei ist, und rechnet die Anfahrt von dessen Standort oder letztem Einsatz bis zur Adresse des Kunden. Das Management legt nur Paket, Preis und Höchstanfahrt fest und kann den Dienst sperren; feste Kunden haben immer Vorrang'),
('Einsatzplanung','Termin anfragen, verschieben, absagen; Serien sehen','Tages- und Wochenplan, Route, Tausch anfragen','Kalender und Karte, Teams zuteilen, Fahrzeiten, Konflikte, Vertretung bei Ausfall'),
('Durchführung','Live-Status, „ist fertig“-Meldung','Check-in und Check-out vor Ort, Checkliste abhaken, Fotos vorher und nachher, Vorfall melden','Übersicht aller laufenden Einsätze, Verspätungen'),
('Sonderbereiche','Fotos und Hinweise zu empfindlichen Stellen hinterlegen','Hinweise und Fotos beim Einsatz sehen, bestätigen','Vorlagen je Objekt, Pflichtfotos festlegen'),
('Qualität','Abnahme, Bewertung, Reklamation mit Foto','Nacharbeit erhalten und erledigen','Stichproben, Mängelliste, Auswertung je Objekt und Team'),
('Nachrichten','Nachrichten zum Objekt oder Einsatz, getippt oder gesprochen; sieht, ob gelesen','Sprechen statt tippen, Text entsteht im Gerät; Übersetzung; bestätigt Anweisungen durch Lesen','Alle Verläufe, Vorlagen, Rundnachrichten; Übersicht, wer was noch nicht gelesen hat'),
('Material','—','Verbrauch buchen, Nachschub und Spezialmaterial anfordern','Bestand, Mindestmengen, Verbrauch je Objekt, Geräte und Schlüssel'),
('Stunden','—','Eigene Stunden und Fahrzeiten einsehen, bestätigen','Soll gegen Ist, Freigabe, Monatsübersicht je Person (ohne Lohnabrechnung)'),
('Abrechnung Kunde','Rechnungen, Leistungsnachweise; zahlt per Link, QR-Code oder Karte','Kann vor Ort mit dem Handy kassieren; Bargeld wird nicht nötig','Rechnungen aus Einsätzen und Material, Sammelrechnung je Kunde, Mahnwesen, Export'),
('Auswertung','Eigene Historie','Eigene Bewertungen','Auslastung, Marge je Objekt, Pünktlichkeit, Reklamationsquote')]
rows=''.join(f'<tr><th scope="row">{E(a_)}</th><td>{E(b)}</td><td>{E(c)}</td><td>{E(d)}</td></tr>' for a_,b,c,d in ROWS)
MORE=[('Schlüssel und Zugänge','Wer hat welchen Schlüssel oder Code, mit Übergabeprotokoll.'),('Ausfall und Vertretung','Krankmeldung in der App, Vorschlag für Ersatz nach Nähe und Qualifikation.'),('Offline-Betrieb','Checklisten und Fotos funktionieren ohne Netz und werden später übertragen.'),('Mehrsprachigkeit','Oberfläche und Chat in mehreren Sprachen für Team und Kunden.'),('Verträge und Serien','Laufzeiten, Preisanpassungen und Kündigungsfristen für wiederkehrende Einsätze.'),('Schäden und Fundsachen','Meldung mit Foto, Benachrichtigung des Kunden, Nachverfolgung.'),('Einarbeitung','Anleitungen je Objekt, kurze Schulungen, Nachweis gelesener Hinweise.'),('Datenschutz und Rechte','Fotos aus Privatwohnungen, Standortdaten und Zeiterfassung brauchen klare Regeln, Einwilligungen und Löschfristen.'),('Ferienwohnungen','Anbindung an Buchungskalender, damit An- und Abreisen automatisch Einsätze auslösen.'),('Arbeitszeitregeln','Pausen, Höchstarbeitszeit und Ruhezeiten bei der Planung prüfen.')]
more=''.join(f'<li><b>{E(a_)}</b>{E(b)}</li>' for a_,b in MORE)
page=f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Einsatz-App für Reinigungsdienste: Struktur und Datenflüsse</title>
<meta name="claude:search" content="Grobkonzept einer Anwendung zur Koordination von Reinigungseinsätzen mit Kunden-Portal, Mitarbeiter-App und Management-Konsole. Die Seite zeigt ein Strukturdiagramm, ein Datenmodell, eine Funktionsübersicht je Rolle und ein Datenflussdiagramm vom Auftrag bis zur Rechnung, auf Deutsch.">
<style>
:root{{--bg:#fbfaf7;--ink:#17212b;--muted:#5a6672;--line:#cfd6dd;--fill:#fff;--soft:#eef2f6;--acc:#0b4fb3;--accfill:#e3edfb}}
@media (prefers-color-scheme: dark){{:root{{--bg:#10161d;--ink:#e9eef3;--muted:#a2adb8;--line:#33404d;--fill:#18212b;--soft:#141c25;--acc:#7fb0ff;--accfill:#16294a}}}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--ink);font:17px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif}}
main{{max-width:1180px;margin:0 auto;padding:44px 22px 80px}}
h1{{font-size:clamp(28px,4.4vw,42px);line-height:1.15;margin:0 0 14px;letter-spacing:-.02em;text-wrap:balance}}
h2{{font-size:24px;margin:56px 0 8px;letter-spacing:-.01em}}
p{{margin:0 0 12px;max-width:74ch}} .lead{{font-size:19px;color:var(--muted)}}
figure{{margin:22px 0 0}} .scroll{{overflow-x:auto;border:1px solid var(--line);border-radius:14px;background:var(--fill);padding:14px}}
svg{{display:block;width:100%;min-width:900px;height:auto;color:var(--ink);font-family:inherit}}
figcaption{{font-size:15px;color:var(--muted);margin-top:10px;max-width:80ch}}
.b{{fill:var(--fill);stroke:currentColor;stroke-width:1.2}} .f{{fill:var(--accfill);stroke:var(--acc);stroke-width:1.8}} .d{{fill:var(--soft);stroke:var(--line);stroke-width:1.2}}
.g{{fill:none;stroke:var(--line);stroke-width:1.2;stroke-dasharray:5 4}} .ln{{fill:var(--soft)}} .ln2{{fill:none}}
.t{{font-size:13px;font-weight:650;fill:currentColor}} .s{{font-size:11.5px;fill:var(--muted)}} .k{{font-size:11px;font-weight:700;letter-spacing:.12em;fill:var(--muted)}}
.l{{font-size:11px;fill:var(--acc);font-weight:600;paint-order:stroke;stroke:var(--fill);stroke-width:4px;stroke-linejoin:round}}
.a{{fill:none;stroke:currentColor;stroke-width:1.3}}
.tw{{overflow-x:auto;margin-top:18px;border:1px solid var(--line);border-radius:14px;background:var(--fill)}}
table{{border-collapse:collapse;width:100%;min-width:820px;font-size:15px}}
th,td{{text-align:left;vertical-align:top;padding:11px 14px;border-bottom:1px solid var(--line)}}
thead th{{font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--muted);background:var(--soft)}}
tbody th{{white-space:nowrap;font-weight:650}} tr:last-child th,tr:last-child td{{border-bottom:0}}
.more{{list-style:none;padding:0;margin:18px 0 0;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}}
.more li{{border:1px solid var(--line);border-radius:12px;background:var(--fill);padding:14px 16px;font-size:15.5px;color:var(--muted)}}
.more b{{display:block;color:var(--ink)}}
</style></head><body><main>
<h1>Einsatz-App für einen Reinigungsdienst</h1>
<p class="lead">Grobkonzept: eine Anwendung mit drei Oberflächen für Kunden, Mitarbeitende und Management. Alle arbeiten auf denselben Daten, jeder sieht nur seinen Teil.</p>

<h2>1. Struktur</h2>
<p>Drei Oberflächen, ein gemeinsamer Kern. Die Module im Kern sind für alle Rollen dieselben; unterschiedlich ist nur, was eine Rolle sehen und ändern darf.</p>
<figure><div class="scroll">{a.out()}</div><figcaption>Kunden-Portal, Mitarbeiter-App und Management-Konsole sprechen dieselbe Schnittstelle an. Der Kern enthält neun Module und greift auf einen Datenbestand sowie fünf Anbindungen zu. Die Website liefert Anfragen und Terminwünsche und erhält freie Termine zurück.</figcaption></figure>

<h2>2. Datenmodell</h2>
<p>Der Einsatz ist der Mittelpunkt. Ein Kunde kann viele Objekte haben, ein Objekt viele Bereiche mit eigenen Hinweisen und Fotos. Alles, was vor Ort passiert, hängt am Einsatz.</p>
<figure><div class="scroll">{m.out()}</div><figcaption>Eine Anfrage von der Website wird zum Angebot und, wenn angenommen, zum Auftrag. Am Einsatz hängen Zuweisung (Zeiten), Checkpunkte, Materialverbrauch, Qualitätsprüfung, Nachrichten und Rechnungspositionen.</figcaption></figure>

<h2>3. Funktionen je Rolle</h2>
<div class="tw"><table><thead><tr><th scope="col">Modul</th><th scope="col">Kunde</th><th scope="col">Mitarbeitende</th><th scope="col">Management</th></tr></thead><tbody>{rows}</tbody></table></div>

<h2>4. Datenflüsse</h2>
<p>Ein Einsatz durchläuft sieben Schritte. Die Zeilen zeigen, wer beteiligt ist; die Pfeile, welche Daten weitergegeben werden.</p>
<figure><div class="scroll">{f.out()}</div><figcaption>Die Anfrage kommt über die Website, das Management erstellt das Angebot und plant, die Mitarbeitenden dokumentieren vor Ort. Aus Zeitstempeln und Verbrauch entstehen ohne erneute Eingabe das Stundenkonto und die Rechnung.</figcaption></figure>

<h2>5. Nachrichten</h2>
<p>Gesprochen wird ins Handy, verschickt wird Text. Die Spracherkennung läuft im Gerät und braucht kein Netz; die Tonaufnahme verlässt das Handy nicht. Jede Nachricht hängt an einem Einsatz oder Objekt und trägt eine Lesebestätigung.</p>
<figure><div class="scroll">{c.out()}</div><figcaption>Sprechen, Erkennung im Gerät, Text prüfen, Versand sobald Netz da ist. Der Absender sieht, wann die Nachricht zugestellt und gelesen wurde; bleibt sie ungelesen, wird erinnert und danach das Büro informiert.</figcaption></figure>

<h2>6. Zahlung</h2>
<p>Ein Zahlungsmodul nach dem Muster von SumUp: Jede Rechnung trägt einen Zahlungslink und einen QR-Code; vor Ort kann das Handy der Mitarbeitenden als Kartenleser dienen. Die Bestätigung des Zahlungsdienstes setzt die Rechnung ohne Zutun auf „bezahlt“.</p>
<figure><div class="scroll">{z.out()}</div><figcaption>Drei Wege zur Zahlung, ein Zahlungsdienst dahinter. Die bestätigte Zahlung aktualisiert die Rechnung, erzeugt die Quittung für den Kunden und geht in die Buchhaltung.</figcaption></figure>

<h2>7. Auswertungen</h2>
<p>Jede Auswertung beantwortet eine Frage der Geschäftsführung und entsteht aus Daten, die ohnehin beim Einsatz anfallen. Niemand muss dafür etwas zusätzlich eintragen.</p>
<div class="tw"><table><thead><tr><th scope="col">Auswertung</th><th scope="col">Frage</th><th scope="col">Woraus sie entsteht</th></tr></thead><tbody>{rep}</tbody></table></div>

<h2>8. Bedienung: einfach, robust, ohne Schnickschnack</h2>
<p>Die Anwendung wird für genau diesen Betrieb gebaut. Maßstab ist, dass jemand mit wenig Schulbildung, wenig Spanisch und nassen Händen sie am ersten Tag ohne Schulung benutzen kann.</p>
<figure><div class="scroll">{u.out()}</div><figcaption>Die Mitarbeiter-App hat vier Bildschirme: Heute, Ankommen, Aufgaben, Abschließen. Auf jedem gibt es eine große Haupttaste.</figcaption></figure>
<ul class="more">{ux}</ul>

<h2>9. Was noch dazugehört</h2>
<ul class="more">{more}</ul>
</main></body></html>'''
