# Alle Angebote an einem Ort. Vorschauen auf der Startseite und Detailseiten entstehen beide aus dieser Datei.
# <i>(…)</i> = Vorschlag, noch zu prüfen.   Zeilen mit «OFFEN: …» = hier fehlt noch Text von Valentin.
P = '<span class="punkt">.</span>'
MAIL = 'kontakt@idechraft.ch'
# Angaben auf der Detailseite: 'reihen' = eigene Abschnitte (Überschrift, Inhalt, was noch fehlt); sonst «Für wen» = ziel, «Was passiert» = ablauf, dazu Modelle, Liste und Hinweis.
# 'schild' und 'darunter' = Titel und Zeile auf dem Wegweiser oder Faltblatt, 'etikett' = kurzer Status.
# Status: (Art, Text)   Arten: da = verfügbar, anfrage, plan, idee
ANGEBOTE = {
 'bei-sich-bleiben': dict(
  titel='Bei sich bleiben', schild='Bei sich bleiben.', darunter='Selbstfürsorgliche Grenzen im Berufsalltag.',
  reihen=[
   ('Darum gehts', '<p>Wenn unterschiedliche Bedürfnisse, hohe Erwartungen und komplexe Lebenslagen aufeinandertreffen, können die eigenen Grenzen im Berufsalltag aus dem Blick geraten.</p>'
    '<p>Dieser Workshop unterstützt euer Team dabei, innezuhalten, den eigenen Raum wahrzunehmen, klare Grenzen zu setzen und dabei in Beziehung zu bleiben sowie Verantwortung zu klären.</p>'
    '<p>Selbstfürsorgliche Grenzen setzen im Kontext von mehrdimensionalen Problem&shy;stellungen.</p>', 'Typische Situationen, 2 bis 3 Beispiele'),
   ('Für wen', 'Teams und Organisationen, Fachpersonen in der Sozialen Arbeit'),
   ('Was wir machen', '<p>Mit drei einfachen Tools erkundet ihr, wie ihr bewusst wählt, bei euch bleibt und eurem Gegenüber zugewandt begegnen könnt.</p>'
    '<p><b>Buffet</b><br><i>(Was möchtest du aufnehmen, was nachfragen, was lässt du dort?)</i></p><p><b>Mein Raum</b><br><i>(Wie viel Platz brauchst du? Was stärkt dich?)</i></p>'
    '<p><b>Perspektive</b><br><i>(Was verändert sich, wenn du die Person in ihrem Raum wahrnimmst und zugleich in deinem bleibst?)</i></p>'),
   ('Was bleibt', '<p>Durch Selbsterfahrung und die Arbeit an eigenen beruflichen Situationen entstehen konkrete Impulse für einen selbstfürsorglichen Umgang mit Nähe und Distanz.</p>'
    '<p><i>(Und ein Anker für den Alltag: «Wenn ich … bemerke, halte ich kurz inne und …»)</i></p>'),
   ('Rahmen', 'Kurz (60 Min.) · intensiv (3 Std.) · Input nach Absprache', 'Ort, Gruppengrösse und Kosten')],
  status=('anfrage', 'Auf Anfrage'), knopf='Workshop anfragen', betreff='Workshop Bei sich bleiben'),
 'umgang-mit-scham': dict(
  titel='Umgang mit Scham', schild='Umgang mit Scham.', darunter='<i>(Für Klassen, Gruppen und Teams)</i>',
  reihen=[
   ('Darum gehts', 'Wie kann ich als junger Mensch lernen, mit Scham umzugehen?', 'Ausgangslage und typische Situationen, 2 Sätze'),
   ('Für wen', 'Jugendliche in Klassen und Gruppen, Lehrpersonen, Eltern, Vereine sowie Teams aus Schulen, Heimen und Institutionen, die junge Menschen begleiten'),
   ('Was wir machen', '<i>(Interaktiver Workshop)</i>', 'Methoden und Übungen, 2 Sätze'),
   ('Was bleibt', '<i>(Scham erkennen, Worte dafür finden und wissen, wo es Unterstützung gibt.)</i>', 'Was nehmen die Teilnehmenden mit? 1 bis 2 Sätze'),
   ('Rahmen', 'Dauer &amp; Kosten nach Absprache', 'Ort und Gruppengrösse')],
  status=('anfrage', 'Auf Anfrage'), knopf='Workshop anfragen', betreff='Workshop Umgang mit Scham'),
 'fachbegleitung': dict(
  titel='Fachbegleitung für Fachpersonen', kurz='Lösungsorientiert und mit systemischem Blick.',
  anlass='Wenn ein Fall festgefahren ist oder die Beziehungsgestaltung in einer komplexen Problemstellung an Grenzen stösst',
  ziel='Fachpersonen', ablauf='Wir schauen gemeinsam von aussen darauf. Lösungsorientiert und mit systemischem Blick.',
  status=('da', 'Bereits verfügbar'), knopf='Fachbegleitung anfragen', betreff='Fachbegleitung'),
 'systemische-supervision': dict(
  titel='Systemische Supervision', kurz='Ab Herbst 2027 · geplantes Angebot',
  anlass='Wir schauen auf Fälle, Rollen, Teamentwicklung und Zusammenarbeit, damit neue Perspektiven entstehen, Reflexion stattfinden kann und ihr handlungsfähig und gesund bleibt.',
  ziel='Führungspersonen und Teams, die professionell mit Menschen arbeiten – etwa in Sozialer Arbeit, Schule, Beratung, Pflege oder Polizei',
  ablauf='<i>(Einzel-, Fall- und Teamsupervision)</i>', status=('plan', 'Geplant ab Herbst 2027'), knopf='Interesse melden', betreff='Supervision ab Herbst 2027'),
 'sozialberatung': dict(
  titel='Externe betriebliche Sozialberatung', schild='Im Betrieb.', darunter='Externe betriebliche Sozialberatung.', zusatz='Die «betriebliche Spitex»', kurz='Beratung für Mitarbeitende und Führungskräfte, auf Abruf oder vor Ort',
  anlass='OFFEN: Anlass, 1 bis 2 Sätze', ziel='Unternehmen, ihre Mitarbeitenden und Führungskräfte',
  ablauf='<i>(Nach einem ersten Gespräch wählen wir das passende Modell, siehe unten.)</i>',
  status=('plan', 'Pilotbetrieb in Vorbereitung'), knopf='Pilotbetrieb besprechen', betreff='Externe betriebliche Sozialberatung',
  aufgaben=['Beratung bei persönlichen und familiären Belastungen', 'Finanzielle Schwierigkeiten und Sozialversicherungs&shy;fragen', 'Konflikte am Arbeitsplatz', 'Umgang mit Überlastung und Stress',
            'Unterstützung bei der Rückkehr nach Krankheit', 'Beratung von Führungskräften bei herausfordernden Situationen', 'Vermittlung an geeignete Fachstellen', 'Präventionsangebote und Workshops'],
  liste='Typische Aufgaben', modelle=[('Auf Abruf', 'Beratung nach individuellem Bedarf'), ('Sprechstunde', 'Ein halber Tag pro Monat vor Ort'), ('Jahreskontingent', 'Vereinbarte Beratungsstunden für Mitarbeitende und Führungskräfte')],
  hinweis=('Vertraulichkeit, 2 bis 3 Sätze', '(Vor dem Start halten wir schriftlich fest, was vertraulich bleibt und welche Aufträge das Unternehmen und die Mitarbeitenden haben.)')),
 'schulbesuche': dict(
  titel='Schulbesuche', schild='In der Schule.', darunter='Workshops und Schulbesuche in Zusammenarbeit mit der Schulsozialarbeit.', kurz='Schulbesuche zu spezifischen Themen, in Kooperation mit der Schulsozialarbeit',
  anlass='OFFEN: Anlass, 1 bis 2 Sätze', ziel='Schulen, Klassen, Lehrpersonen und die Schulsozialarbeit',
  ablauf='OFFEN: Ablauf eines Schulbesuchs, 2 Sätze', status=('idee', 'Idee'), knopf='Über die Idee sprechen', betreff='Schulbesuch',
  quer=('umgang-mit-scham', 'Schon möglich: Workshop «Umgang mit Scham»')),
 'im-wald': dict(
  titel='Unterwägs im Wald', schild='Im Wald.', darunter='Systemisches Einzelcoaching in Bewegung.', kurz='Systemisches Coaching für Einzelpersonen',
  anlass='Wir sind mit einem Thema unterwegs. Ich gehe mit dir mit – und mit den Dingen, die da sind.', ziel='Einzelpersonen',
  ablauf='Wir nutzen die Bewegung des Körpers, um auch innere Prozesse in Bewegung zu bringen – und den Ausgleich, die Gelassenheit und die Kraft des Waldes. Unterwegs in der Natur begleite ich dich ein Stück auf deinem Weg.',
  status=('anfrage', 'Auf Anfrage, nach Abklärung'), knopf='Kostenloses Erstgespräch', betreff='Coaching im Wald', link='#erstgespraech'),
 'werkzeugkasten': dict(
  titel='Interaktiver Werkzeugkasten', zusatz='ein wachsendes Toolkit', kurz='Praxiswissen und Austausch',
  anlass='Best Practice, gemeinsamer Werkzeugkoffer &amp; Austausch unter Coaches.', ziel='Von Coaches für Coaches, von Coaches für Coachees',
  ablauf='Zwei Werkzeuge sind frei zugänglich. Weitere können nach einer Registrierung genutzt werden.', status=('plan', 'Im Aufbau, zwei Werkzeuge sind frei'), knopf='Kontakt aufnehmen', betreff='Werkzeugkasten für Coaches', etikett='Im Aufbau', liste='Was mit der Zeit dazukommt',
  aufgaben=['Systemische Fragen', 'Coachingmethoden', 'Digitale Skalierungs&shy;instrumente', 'Seilübungen', 'Ressourcensammlungen', 'Arbeitsblätter', 'Erfahrungswissen aus der Praxis', 'Kollegialer Austausch']),
 'zu-gast': dict(
  titel='Zu Gast.', zusatz=f'by coachery{P}', kurz='Events und Lesungen', etikett='In Planung', liste='Mögliche Themenabende',
  anlass='<i>(Ich lade Menschen mit unterschiedlichen Erfahrungen, Fachkenntnissen und Geschichten ein und moderiere die Begegnung.)</i>',
  ziel='OFFEN: Für wen sind die Abende?', ablauf='Events und Lesungen<br><i>(In einer Buchhandlung, einem Café oder irgendwann i dä Stubä)</i>',
  status=('plan', 'In Planung, zurzeit ist kein Abend festgelegt'), knopf='Kontakt aufnehmen', betreff='Zu Gast by coachery',
  aufgaben=['Schlafqualität mit einer Fachperson für Schlafmedizin', 'Scham und die Beziehung zu uns selbst', 'Die Kunst des Zuhörens', 'Innere Freundschaft', 'Was uns als Menschen verbindet',
            'Grenzen setzen und in Beziehung bleiben', 'Eine Lesung mit anschliessendem Gespräch']),
 'essays': dict(
  titel='Essays', zusatz='Texte von Valentin', kurz='Texte von Valentin', wie='Wie lesen', anlass='OFFEN: Worum geht es in deinen Texten? 1 Satz', ziel='OFFEN: Für wen schreibst du?', ablauf='<i>(Lesen, wenn ein Thema dich gerade beschäftigt)</i>',
  status=('plan', 'Im Aufbau'), knopf='Zu einem Text schreiben', betreff='Essay'),
 'laden': dict(
  titel='Lädely', kurz='Für Einzelpersonen und Coaches', anlass='<i>(Fragen für deine Situation, Werkzeuge für deine Arbeit)</i>', ziel='Einzelpersonen und Coaches',
  ablauf='Fragen kommen innerhalb von 3–5 Werktagen zu dir. Bezahlt wird unkompliziert per Twint.', status=('da', 'Persönliche Fragen verfügbar'), status2=('plan', 'Produkte im Aufbau'), knopf='Zum Lädely schreiben', betreff='Lädely'),
}
# Seiten: Adresse, Name, Titel gross, Leuchtstift-Wort, Farbe, Angebote darauf, Beschreibung für Suchmaschinen und Link-Vorschau
SEITEN = [
 dict(id='workshops', name='Workshops', titel='{Workshops}', lead='Für Organisationen und Teams', farbe='gischt', angebote=['bei-sich-bleiben', 'umgang-mit-scham'], frage='Wie bleibst du bei dir, wenn alle etwas von dir wollen?', bild=('st-workshops', '0 0 1000 500', 'Zwei Stühle in einem Seilkreis, einer davon steht auf dem Kopf. Ein dritter steht etwas entfernt ausserhalb'),
      text='Workshops für Organisationen, Teams und Schulen: «Bei sich bleiben» und «Umgang mit Scham». Auf Anfrage.'),
 dict(id='supervision', name='Supervision', titel='{Supervision} &amp; Fachbegleitung', lead='Für Führungspersonen, Fachpersonen und Teams', farbe='apri', angebote=['fachbegleitung', 'systemische-supervision'], frage='Was beschäftigt euch als Team gerade?', bild=('st-supervision', '0 0 1000 440', 'Korallenrote Stühle in einem offenen Halbkreis'),
      text='Fachbegleitung für Fachpersonen, bereits verfügbar. Systemische Supervision ist ab Herbst 2027 geplant.'),
 dict(id='unterwegs', name=f'coachery{P} Unterwägs', titel=f'coachery{P} {{Unterwägs}}', lead='Im Betrieb, in der Schule und im Wald.', farbe='wasser', angebote=['sozialberatung', 'schulbesuche', 'im-wald'], frage='Was wird möglich, wenn wir uns dort begegnen, wo dein Alltag stattfindet?', dazu='<i>(Manchmal braucht es jemanden, der vorbeikommt, mitdenkt, nachfragt oder ein Stück mitgeht.)</i>', bild=('st-unterwegs', '0 0 600 450', 'Ein korallenroter Stuhl auf Rollschuhen fährt einen Weg entlang, in der Ferne steht ein oranger Wegweiser. Antippen: Er fährt eine Runde'),
      text='Externe betriebliche Sozialberatung, Schulbesuche und systemisches Coaching im Wald.'),
 dict(id='coaches', name=f'coachery{P} für Coaches', titel=f'coachery{P} für {{Coaches}}', lead='Praxiswissen und Austausch', farbe='wand', angebote=['werkzeugkasten'], frage='Welche Frage hat in einem deiner Coachings etwas verändert?', bild=('st-coaches', '60 0 440 430', 'Auf einem korallenroten Stuhl liegt der halb geöffnete Organizer Hab &amp; Gut: Zwei Fragekarten schauen heraus, ein Stift steckt in der Lasche'), skala=True,
      text='Ein interaktiver, wachsender Werkzeugkasten für Coaches. Zwei Übungen sind frei zugänglich.'),
 dict(id='zu-gast', name=f'Zu Gast by coachery{P}', titel='{Zu Gast}.', by=True, lead='Events und Lesungen', farbe='apri', angebote=['zu-gast'], frage='Wem würdest du gerne einmal zuhören?', bild=('st-zu-gast', '70 0 530 440', 'Über einem korallenroten Stuhl baumelt ein silbernes Mikrofon. Daneben steht ein Plattenspieler auf einem Höckerchen und am Boden eine kleine Topfpflanze'),
      text='Events und Lesungen. In Planung.'),
 dict(id='essays', name='Essays', titel='{Essays}', lead='Texte von Valentin', farbe='gischt', angebote=['essays'], frage='Welcher Gedanke lässt dich gerade nicht los?', bild=('st-essays', '60 0 440 430', 'Auf einem korallenroten Stuhl liegt ein aufgeschlagenes Buch'), text='Essays von Valentin Lerchi über Scham, Grenzen, Eigenverantwortung, innere Freundschaft und Beziehung.'),
 dict(id='laden', name=f'Lädely{P}', titel=f'{{Lädely}}{P}', lead='Für Einzelpersonen und Coaches', farbe='puder', angebote=['laden'], frage='Was könntest du gerade gut gebrauchen?', bild=('st-laden', '60 0 440 430', 'Auf einem korallenroten Stuhl steht der Coachery-Shopper'), text='Persönliche Fragen für Einzelpersonen und Coaches, Zeugs für Coaches und Alltagszeug.'),
 dict(id='ueber-mich', name='Über mich', titel=f'{{Valentin}} Lerchi{P}', oben='Wer fragt hier eigentlich?', farbe='apri', angebote=[], bild=('st-valentin', '0 0 300 548', 'Valentin Lerchi sitzt mit überschlagenem Bein auf einem korallenroten Stuhl und lacht, im Siebdruck'),
      unten='<p class="kopfzeilen"><span>Sozialarbeiter BSc, Fragender,</span><span>Perspektivenwechsler</span><span>&amp; natürlich Coach mit @@HERZ@@</span></p>', text='Valentin Lerchi: Ausbildungen, Haltung, Arbeitsweise und was er sonst im Rucksack hat.'),
 dict(id='kontakt', name='Kontakt', titel='Nimm {Platz}.', farbe='wand', angebote=[], licht=True, lead='Dein Leben, dein Platz.<br>Mein ehrliches Interesse an dir.', frage='Was führt dich zu mir?', dazu='<i>(Ich freue mich, von dir zu hören.)</i>',
      bild=('st-platz', '24 0 644 462', 'Valentin Lerchi sitzt links auf einem korallenroten Stuhl und lacht. Rechts steht ein freier Stuhl, ihm zugedreht, dazwischen ein Hocker mit einer Zimmerpflanze'),
      unten='<p class="wahl"><a class="btn" href="#nachricht">Nachricht schreiben</a><a class="btn hohl" href="#erstgespraech">Kostenloses Erstgespräch</a></p>', text='Nimm Platz und schreib mir. Das erste Gespräch ist unverbindlich und kostenlos.'),
]
# Startseite, hängende Tafel: Ziel, Titel, für wen, leiser Zusatz, kleines Bild
HAUPT = [
 ('workshops', 'Workshops.', 'Für Organisationen und Teams', '', 'k-workshops'),
 ('supervision', 'Systemische Supervision.', 'Für Fachpersonen, Führungspersonen und Teams', 'ab Herbst 2027', 'k-supervision'),
 ('unterwegs', 'Unterwägs.', 'Im Betrieb, in der Schule und im Wald', '', 'k-unterwegs'),
]
# Startseite, hängende Tafel, hinter «& mehr.»: Ziel, Titel, eine kurze Zeile
ZETTEL = [
 ('sozialberatung', 'Für Betriebe', 'Betriebliche Sozialberatung'),
 ('schulbesuche', 'Für Schulen', 'Workshops und Schulbesuche'),
 ('coaches', 'Für Coaches', 'Werkzeuge und Austausch'),
 ('zu-gast', 'Zu Gast', 'Events und Lesungen'),
 ('essays', 'Essays', 'Texte von Valentin'),
 ('laden', f'Lädely{P}', 'Für Einzelpersonen und Coaches'),
]
