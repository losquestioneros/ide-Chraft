# Baut Badi v39: eine Vorschau-Datei (badi-v39.html) und die echten Seiten als Ordner (badi-v39/workshops/index.html …)
import os, re, shutil, sys
from urllib.parse import quote
H = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, H)
from angebote import ANGEBOTE, SEITEN, MAIL, P, ZETTEL, HAUPT
O = H + '../'
t = open(O + 'badi-v29.html').read()
IDS = [s['id'] for s in SEITEN]
STRICH = '''<svg class="stift" viewBox="0 -50 434 100" preserveAspectRatio="none" aria-hidden="true"><mask id="s1721" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z1" pathLength="1" d="M-21.0 7.2L-5.0 7.2L69.0 3.5L143.0 0.3L217.0 -2.5L291.0 -4.7L365.0 -6.5L439.0 -7.8L455.0 -7.8"/></mask><mask id="s1722" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z2" pathLength="1" d="M449.9 -0.8L433.9 -0.8L372.6 3.5L311.4 7.7L250.1 11.8L188.8 15.8L127.6 19.7L66.3 23.6L50.3 23.6"/></mask><mask id="s1723" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z3" pathLength="1" d="M52.3 27.1L68.3 27.1L104.3 26.4L140.3 26.0L176.3 25.8L212.3 25.8L248.3 26.0L284.3 26.4L300.3 26.4"/></mask><path mask="url(#s1721)" d="M32.2 -7.6L63.9 -9.6L67.4 -8.3L95.6 -10.7L99.1 -9.4L127.4 -11.4L159.1 -12.6L190.8 -14.3L222.5 -15.9L254.2 -16.8L285.9 -17.4L317.6 -18.4L349.4 -20.0L381.1 -21.4L412.8 -21.9L439.5 -21.6Q444.5 -21.6 442.6 -17.0L436.2 -1.9Q433.5 4.6 426.5 4.7L401.8 5.3L370.1 6.9L338.4 8.3L306.6 9.0L274.9 9.3L246.7 8.8L243.2 10.1L215.0 10.3L211.5 11.6L179.8 12.9L148.1 13.5L116.4 13.6L84.6 14.2L52.9 15.8L21.2 17.7L-5.5 19.0Q-10.5 19.2 -8.4 14.6L-2.4 1.4Q0.5 -5.0 7.5 -5.5Z"/><path mask="url(#s1722)" d="M105.2 10.4L138.6 7.8L142.1 9.1L172.1 5.7L205.5 2.8L209.0 4.1L238.9 0.1L272.3 -1.4L305.7 -2.4L339.1 -4.7L372.6 -7.8L406.0 -10.1L434.4 -11.7Q439.4 -12.0 437.2 -7.5L431.4 4.7Q428.4 11.0 421.4 11.6L395.0 14.0L361.6 16.7L328.1 18.0L298.2 17.9L294.7 19.2L261.3 21.7L227.9 24.5L194.5 26.5L161.1 28.1L131.1 29.3L127.6 30.6L94.2 33.3L65.8 34.3Q60.8 34.5 63.2 30.1L68.5 20.2Q71.8 14.1 78.8 13.3Z"/><path mask="url(#s1723)" d="M109.8 17.2L145.8 14.7L149.3 16.0L181.8 16.3L217.8 15.8L221.3 17.1L253.8 17.0L284.8 16.1Q289.8 15.9 287.5 20.4L282.0 31.2Q278.8 37.5 271.8 37.2L242.8 36.2L206.8 36.0L174.3 33.7L170.8 35.0L138.3 34.2L134.8 35.5L98.8 36.4L67.8 36.1Q62.8 36.0 65.4 31.8L70.1 24.3Q73.8 18.3 80.8 18.1Z"/></svg>'''
STRICH2 = '''<svg class="stift" viewBox="0 -50 249 100" preserveAspectRatio="none" aria-hidden="true"><mask id="s1731" maskUnits="userSpaceOnUse" x="-40" y="-90" width="329" height="190"><path class="z1" pathLength="1" d="M-21.0 4.1L-5.0 4.1L38.2 0.5L81.3 -2.3L124.5 -4.1L167.7 -5.1L210.8 -5.2L254.0 -4.5L270.0 -4.5"/></mask><mask id="s1732" maskUnits="userSpaceOnUse" x="-40" y="-90" width="329" height="190"><path class="z2" pathLength="1" d="M258.9 2.5L242.9 2.5L209.7 4.6L176.5 7.2L143.3 10.3L110.0 13.7L76.8 17.7L43.6 22.1L27.6 22.1"/></mask><path mask="url(#s1731)" d="M32.9 -10.3L65.2 -13.3L68.7 -12.0L97.6 -16.5L101.1 -15.2L130.0 -17.3L162.4 -19.0L194.8 -20.0L227.1 -18.3L254.5 -17.7Q259.5 -17.6 257.6 -12.9L251.2 2.5Q248.5 9.0 241.5 8.7L216.1 8.0L183.7 7.1L154.9 7.6L151.4 8.9L119.0 10.2L90.1 9.5L86.6 10.8L54.2 12.8L21.9 13.8L-5.5 14.6Q-10.5 14.8 -8.4 10.3L-2.5 -2.1Q0.5 -8.5 7.5 -8.9Z"/><path mask="url(#s1732)" d="M82.3 5.7L115.5 1.9L119.0 3.2L148.8 -2.2L182.0 -3.5L185.5 -2.2L215.2 -6.8L243.5 -8.9Q248.4 -9.2 246.3 -4.7L240.4 8.1Q237.4 14.4 230.5 15.0L204.2 17.3L174.5 17.4L171.0 18.7L137.8 21.2L108.0 24.0L104.5 25.3L71.3 28.6L43.0 32.8Q38.1 33.5 40.4 29.1L45.8 18.9Q49.1 12.7 55.9 11.2Z"/></svg>'''


def e(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:100])
    t = t.replace(a, b)


def text(v):
    """Text, Vorschlag oder Platzhalter"""
    return f'<span class="tv"><small>{v[7:]}</small></span>' if v.startswith('OFFEN: ') else v


def status(o):
    return ''.join(f'<span class="stand {a}">{x}</span>' for a, x in [o['status']] + ([o['status2']] if 'status2' in o else []))


def post(o, klasse='btn'):
    return f'<a class="{klasse}" href="mailto:{MAIL}?subject={quote(o["betreff"])}">{o["knopf"]}</a>'


def fakten(o):
    z = [('Anlass', text(o['anlass'])), ('Zielgruppe', text(o['ziel'])), ('Ablauf', text(o['ablauf'])), ('Status', status(o)),
         ('Kontakt', f'{post(o)}<a class="adresse" href="mailto:{MAIL}?subject={quote(o["betreff"])}">{MAIL}</a>')]
    return '<dl class="fakten">' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in z) + '</dl>'


def angebot(k):
    """Angaben als ruhige Liste, für Seiten ohne hängende Tafel"""
    return '<article class="angebot allein">' + fakten(ANGEBOTE[k]) + '</article>'


def vorschau(k):
    o = ANGEBOTE[k]
    return f'<a class="vorschau" href="#{k}"><b>{o["titel"]}</b><span>{o["kurz"]}</span></a>'


def marke(seiten, h):
    return f'<!--auf:{seiten}-->{h}<!--/auf-->'


def nur(wo, h):
    """nur auf der Startseite oder nur auf der Unterseite sichtbar; setzt die Klasse auf das erste Element"""
    i = re.match(r'<\w+', h).end()
    m = re.match(r'<\w+[^>]*?class="', h)
    h = h[:m.end()] + f'nur-{wo} ' + h[m.end():] if m else h[:i] + f' class="nur-{wo}"' + h[i:]
    return f'<!--nur:{wo}-->{h}<!--/nur-->'


e('<title>Coachery Badi v29</title>', '<title>Coachery Badi v39</title>')
e('<html lang="de-CH">', '<html lang="de-CH" data-basis="">')

e('<section class="band fach gischt" id="fachbegleitung">', '<section class="band fach gischt" id="fach">')

# ---------- Startseite oben ----------
i = t.index('<div class="gr mitallerlei">')
j = t.index('</div><div class="aktion">', i)
t = t[:i] + '<p class="lead">Ein Ort für Begegnung, Austausch und persönliche wie professionelle Entwicklung.</p><p class="lead">Hier wird gelacht, gefragt &amp; nachgefragt, zugehört und Wissen geteilt.</p></div>' + t[j:]
i = t.index('<h1><span class="rundums">')
j = t.index('</h1>', i)
t = t[:i] + '<h1><span class="rundums">Workshops,</span> <span class="rundums">systemische Supervision</span> <span class="rundums">&amp; nat<span class="uepunkte">ü</span>rlich <span class="m">' + STRICH + 'Coaching</span>.</span>' + t[j:]
i = t.index('<div class="in einstieg">')
j = t.index('<main>', i)
held = t[i:j].rstrip()
assert held.endswith('</div>')
t = t[:i] + marke('start', held[:-6].replace('<div class="in einstieg">', '<div class="in einstieg" data-auf="start">', 1)) + '</div>\n' + t[j:]
e('<a class="btn" href="#workshops">Angebote entdecken', '<a class="btn" href="#angebote">Angebote entdecken')
_h = lambda d, w=5: f'<path d="{d}" stroke="#b3a486" stroke-width="{w}"/><path d="{d}" stroke="#fbf4e4" stroke-width="{w - 1.6}"/><path d="{d}" stroke="#cdbd9c" stroke-width="{w - 1.4}" stroke-linecap="butt" stroke-dasharray="1.3 3"/>'
SCHLAUFE = '<svg class="schlaufe" viewBox="0 0 22 50" aria-hidden="true"><g fill="none" stroke-linecap="round">' + _h('M11 8V42', 4.6) + '</g></svg>'
AUFHAENGER = ('<svg class="aufhaenger" viewBox="0 0 600 124" aria-hidden="true"><g fill="none" stroke-linecap="round" stroke-linejoin="round">' + _h('M300 22L30 112', 6) + _h('M300 22L570 112', 6)
              + _h('M22 104C18 116 40 122 40 110C40 100 20 104 26 116L16 124', 5) + _h('M578 104C582 116 560 122 560 110C560 100 580 104 574 116L584 124', 5)
              + '</g><circle cx="300" cy="18" r="15" fill="#ff8f66" stroke="#083f49" stroke-width="4"/><path d="M291 13a10 10 0 0 1 8-5" fill="none" stroke="#ffd2bf" stroke-width="3" stroke-linecap="round"/></svg>')
PFEIL = '<svg class="mpfeil" viewBox="0 0 60 60" aria-hidden="true"><circle cx="30" cy="30" r="28" fill="#ff8f66"/><path d="M30 17V42M19 31.500L30 42.500 41 31.500" fill="none" stroke="#083f49" stroke-width="5.500" stroke-linecap="round" stroke-linejoin="round"/></svg>'
bretter = ''.join(f'<li class="reihe"><a class="brettli haupt{n}" href="#{z}">{SCHLAUFE}{SCHLAUFE}<svg class="bbild" data-bild="{bild}" viewBox="0 0 320 170" aria-hidden="true"></svg><span class="btext"><b>{t_}</b><span>{x}</span>' + (f'<small>{zu}</small>' if zu else '') + '</span></a></li>' for n, (z, t_, x, zu, bild) in enumerate(HAUPT, 1))
rest = ''.join(f'<li class="reihe"><a class="brettli schlank" href="#{z}">{SCHLAUFE}{SCHLAUFE}<span class="btext"><b>{n}</b><span>{x}</span></span></a></li>' for z, n, x in ZETTEL)
einstiege = ('<section class="band t-creme einstiege" id="angebote" data-auf="start"><div class="in"><div class="tafelwerk" id="tafelwerk"><div class="reihe hangschild">' + AUFHAENGER
             + f'<h2><button type="button" class="tafel" id="tafel" aria-expanded="false" aria-controls="rolle1"><span class="ttitel">coachery{P} Angebote</span><span class="thinweis">Ausrollen für den Überblick.<br>Weiterscrollen zum Entdecken.</span>{PFEIL}</button></h2></div>'
             + f'<div class="rolle" id="rolle1" hidden><ul>{bretter}</ul><div class="reihe"><button type="button" class="brettli undmehr" id="undmehr" aria-expanded="false" aria-controls="rolle2">{SCHLAUFE}{SCHLAUFE}<span>&amp; <span class="m">{STRICH2}mehr</span>{P}</span>{PFEIL}</button></div>'
             + f'<div class="rolle" id="rolle2" hidden><ul>{rest}</ul></div></div></div></div></section>')
def faktentafel(k, zusatz=''):
    o = ANGEBOTE[k]
    fakt = lambda a, b: f'<li class="reihe"><div class="brettli fakt">{SCHLAUFE}{SCHLAUFE}<b>{a}</b><span>{text(b)}</span></div></li>'
    reihen = [('Für wen', o['ziel']), (o.get('wie', 'Was passiert'), o.get('was', o['ablauf']))]
    if 'modelle' in o:
        reihen.append(('Modelle', '<br>'.join(f'<b class="mname">{a}</b> {b}' for a, b in o['modelle'])))
    if 'lange' in o:
        reihen.append(('Wie lange', o['lange']))
    titel = re.sub('(Werkzeug|Fach|Sozial)(kasten|begleitung|beratung)', r'\1&shy;\2', o['titel'])
    return (f'<div class="tafelwerk" data-auto><div class="reihe hangschild">{AUFHAENGER}<h2><button type="button" class="tafel" aria-expanded="true" aria-controls="rolle-{k}"><span class="ttitel">{titel}</span>'
            + (f'<span class="thinweis">{zusatz}</span>' if zusatz else '') + f'{PFEIL}</button></h2></div><div class="rolle" id="rolle-{k}"><ul>{"".join(fakt(a, b) for a, b in reihen)}'
            f'<li class="reihe"><a class="brettli anfrage" href="mailto:{MAIL}?subject={quote(o["betreff"])}">{SCHLAUFE}{SCHLAUFE}<span><b>{o["knopf"]}</b><span>{MAIL}</span></span></a></li>'
            f'<li class="reihe etikett"><span>{SCHLAUFE}{o.get("etikett", o["status"][1])}</span></li></ul></div></div>')


def wseite(seite, k, oben='', unten='', zusatz=None, um=False):
    """ein Angebot auf der Detailseite: links der Anlass, rechts die hängende Tafel"""
    o = ANGEBOTE[k]
    a = o['anlass']
    h = oben + (f'<p class="tv"><small>{a[7:]}</small></p>' if a.startswith('OFFEN: ') else f'<p class="wgross">{a}</p>') + unten
    if 'liste' in o:
        h += f'<details class="ganz"><summary>{o["liste"]}</summary><ul class="punkte">' + ''.join(f'<li>{x}</li>' for x in o['aufgaben']) + '</ul></details>'
    if 'hinweis' in o:
        h += f'<p class="tv whinweis"><small>{o["hinweis"][0]}</small><i>{o["hinweis"][1]}</i></p>'
    if 'quer' in o:
        h += f'<p class="querlink"><a href="#{o["quer"][0]}">{o["quer"][1]}</a></p>'
    return marke(seite, f'<section class="band t-creme wseite{" wumgekehrt" if um else ""}" id="{k if k not in IDS else k + "-tafel"}" data-auf="{seite}"><div class="in"><div class="wtext">{h}</div>{faktentafel(k, o.get("zusatz", "") if zusatz is None else zusatz)}</div></section>')


BYLINE = f'<p class="byline">by coachery{P}</p>'

# ---------- Seitenköpfe ----------
stift = re.search(r'<svg class="stift".*?</svg>', t[t.index('id="lesestoff"'):], re.S)[0]
koepfe = ''
for s in SEITEN:
    k = re.sub(r'(id="|url\(#)', r'\g<1>kopf-' + s['id'] + '-', stift)
    titel = re.sub(r'\{(.*?)\}', lambda m: f'<span class="m">{k}{m[1]}</span>', s['titel'])
    sprung = ''.join(f'<li><a href="#{x}">{ANGEBOTE[x]["titel"]}</a>{status(ANGEBOTE[x])}</li>' for x in s['angebote']) if len(s['angebote']) > 1 else ''
    einzel = f'<p class="kopfstand">{status(ANGEBOTE[s["angebote"][0]])}</p>' if not sprung else ''
    if 'bild' in s:   # neue Art: Bild und eine Frage statt Liste und Status
        b = s['bild']
        koepfe += marke(s['id'], f'<section class="band seitenkopf bildkopf {s["farbe"]}" id="kopf-{s["id"]}" data-auf="{s["id"]}"><div class="in"><div><h1>{titel}</h1>{BYLINE if "by" in s else ""}<p class="lead">{s["lead"]}</p><p class="kfrage">{s["frage"]}</p></div><svg data-bild="{b[0]}" class="kopfbild" viewBox="{b[1]}" role="img" aria-label="{b[2]}"></svg></div></section>')
        continue
    koepfe += marke(s['id'], f'<section class="band seitenkopf {s["farbe"]}" id="kopf-{s["id"]}" data-auf="{s["id"]}"><div class="in"><h1>{titel}</h1><p class="lead">{s["lead"]}</p>' + (f'<ul class="sprung">{sprung}</ul>' if sprung else einzel) + '</div></section>')


def band(seite, h, farbe='t-creme'):
    return marke(seite, f'<section class="band {farbe} angebote" data-auf="{seite}"><div class="in">{h}</div></section>')


FREI = ('<section class="band himmel zugang" data-auf="coaches"><div class="in"><div class="zugaenge"><form class="zugangform"><h3>Zugang zum Werkzeugkasten</h3><p><i>(Mit deiner E-Mail-Adresse öffnest du alle Werkzeuge. Ich brauche sie nur für deinen Zugang.)</i></p>'
        '<label>E-Mail-Adresse<input type="email" name="zugang" id="zugangmail" autocomplete="email" required></label><button class="btn">Zugang anfragen</button><p class="antwort2" role="status"></p></form>'
        '<form class="zugangform frei"><h3>Angebotsinfos, freiwillig</h3><p><i>(Hin und wieder eine Nachricht zu neuen Werkzeugen und Angeboten. Unabhängig vom Zugang, abbestellen geht jederzeit.)</i></p>'
        '<label>E-Mail-Adresse<input type="email" name="infos" id="infosmail" autocomplete="email" required></label><button class="btn hohl">Infos abonnieren</button><p class="antwort2" role="status"></p></form></div></div></section>')
extra = {
    'supervision': wseite('supervision', 'fachbegleitung'),
    'unterwegs': wseite('unterwegs', 'sozialberatung') + wseite('unterwegs', 'schulbesuche', um=True) + wseite('unterwegs', 'im-wald'),
    'coaches': wseite('coaches', 'werkzeugkasten'),
    'zu-gast': wseite('zu-gast', 'zu-gast'),
    'essays': wseite('essays', 'essays'),
    'laden': band('laden', angebot('laden')),
}
_i = t.index('<article class="mit t-creme" id="grenzen">')
_ganz = re.search(r'<details class="ganz">.*?</details><a class="btn"[^>]*>.*?</a></details>', t[_i:], re.S)[0]
_ganz = re.sub(r'<a class="btn" href="mailto[^>]*>Workshop für mein Team anfragen</a></details>$', '</details>', _ganz)
_finger = re.search(r'<svg class="finger".*?</svg>', t[_i:], re.S)[0]
_leer = re.findall(r'<article class="leer">.*?</article>', t[_i:], re.S)[:2]
_inputs = re.search(r'<div class="inputs">.*?</details></div>', t[_i:], re.S)[0]
# Startseite: nur die zwei Haupt-Workshops, alles Weitere steht auf der Detailseite
for h in _leer + [_inputs]:
    e(h, '')
extra['workshops'] = (wseite('workshops', 'bei-sich-bleiben', unten=_ganz, zusatz=ANGEBOTE['bei-sich-bleiben']['kurz']) + marke('workshops',
    '<section class="band puder probierraum" data-auf="workshops"><div class="in"><h2>Mein Raum</h2><p class="lead"><i>(Mit einem Seil legst du deinen eigenen Raum. Wie viel Platz brauchst du?)</i></p>'
    '<svg id="raumbild" viewBox="0 0 800 590" role="img" aria-label="Eine Figur steht in ihrem Seilkreis"></svg><label class="regler"><span><i>(eng)</i></span><input type="range" id="raumregler" min="0" max="100" value="34" aria-label="Grösse des Seilkreises"><span><i>(weit)</i></span></label></div></section>')
    + wseite('workshops', 'umgang-mit-scham', oben=_finger, unten='<p class="querlink"><a href="#schulbesuche">Für Schulen: Schulbesuche zu spezifischen Themen (Idee)</a></p>', zusatz='<i>(Für Klassen, Gruppen und Teams)</i>', um=True)
    + marke('workshops', f'<section class="band t-creme weitere" data-auf="workshops"><div class="in"><div class="chat">{"".join(_leer)}</div>{_inputs}</div></section>'))
WO = [('workshops', 'start'), ('supervision', 'start,supervision'), ('fach', 'start'), ('raum', 'start,coaches'), ('unterwegs', 'start,unterwegs'), ('coaches', 'start'),
      ('gast', 'start,zu-gast'), ('lesestoff', 'start,essays'), ('laedeli', 'start,laden'), ('ich', 'start')]
m0 = t.index('<main>') + 6
for sid, wo in WO:
    a = re.compile(rf'<section[^>]*id="{sid}"').search(t, m0).start()
    b = t.index('</section>', a) + 10
    h = t[a:b]
    assert h.count('<section') == 1, sid
    h = h.replace('<section', f'<section data-auf="{wo.replace(",", " ")}"', 1)
    vor = {'workshops': extra['workshops'], 'raum': extra['coaches'], 'supervision': extra['supervision'], 'unterwegs': extra['unterwegs'], 'gast': extra['zu-gast'], 'lesestoff': extra['essays'], }.get(sid, '')
    nach = {'raum': marke('coaches', FREI), 'laedeli': extra['laden'], 'supervision': wseite('supervision', 'systemische-supervision', um=True)}.get(sid, '')
    t = t[:a] + vor + marke(wo, h) + nach + t[b:]
t = t.replace('<main>', '<main>' + marke('start', einstiege) + koepfe, 1)


def drin(sid, a, b, n=1):
    """ersetzt innerhalb eines Abschnitts"""
    global t
    i = re.compile(rf'<(?:section|article)[^>]*id="{sid}"').search(t, m0).start()
    j = t.index('</section>', i)
    h = t[i:j]
    assert h.count(a) == n, (sid, h.count(a), a[:80])
    t = t[:i] + h.replace(a, b) + t[j:]


def hole(sid, muster):
    i = re.compile(rf'<(?:section|article)[^>]*id="{sid}"').search(t, m0).start()
    return re.search(muster, t[i:t.index('</section>', i)], re.S)[0]


def ganzunten(sid, seite, was):
    """Startseite: der Knopf zur Detailseite steht immer ganz am Schluss eines Abschnitts"""
    global t
    i = t.index('</section>', re.compile(rf'<section[^>]*id="{sid}"').search(t, m0).start())
    t = t[:i] + nur('start', f'<div class="in abschluss"><a class="btn" href="#{seite}">{was}</a></div>') + t[i:]



# Workshops: Fakten direkt beim Workshop, der Titel steht auf der Unterseite schon oben
for h in (hole('workshops', r'<h2 class="gruppe haupt">.*?</h2>'), hole('workshops', r'<p class="gr">.*?</p>')):
    drin('workshops', h, nur('start', h))
h = hole('grenzen', r'<p><b>Workshop kurz.*?</b></p>')
drin('workshops', h, nur('start', h))
h = hole('workshops', r'<p>Wie kann ich als junger Mensch.*?</p><p class="unterzeile lehr">.*?</p>')
p1, p2 = h.split('</p>', 1)
p1 += '</p>'
drin('workshops', h, nur('start', p1) + nur('start', p2))
# Supervision: auf der Unterseite bleiben nur die Lampen
i = t.index('id="supervision"', m0)
h = hole('supervision', r'<div class="in zwei"><div>.*?</div></div>')
drin('supervision', h, '<div class="in zwei">' + nur('start', h[len('<div class="in zwei">'):]) + nur('seite', '<div><p class="seilsatz"><i>(Dieselbe Stelle, zwei Blickwinkel. Tipp die Lampen an.)</i></p></div>'))
# Unterwägs
h = hole('unterwegs', r'<div class="in">.*?</div></div></div>')
k = h.index('<div class="unt"><div class="slot">')
neu = h[:k] + '<div class="vorschauen">' + ''.join(vorschau(x) for x in ('sozialberatung', 'schulbesuche', 'im-wald')) + '</div></div>'
drin('unterwegs', h, nur('start', neu))
# Coaches
h = hole('coaches', r'<div><h2 class="marke">.*?</a></div>')
drin('coaches', h, h.replace('<p class="tv"><small>Beschreibung, 2 bis 3 Sätze</small></p>', f'<p class="lead">{ANGEBOTE["werkzeugkasten"]["ablauf"]}</p>').replace('<a class="btn" href="#laedeli">Zeugs für Coaches</a>', '<p class="wahl"><a class="btn hohl" href="#laden">Zeugs für Coaches</a></p>'))
# Ressourcensammlung als freie Übung
h = hole('raum', r'<h3 class="uz">Ressourcensammlung</h3>')
drin('raum', h, h + nur('seite', '<p class="freiwerk"><span class="stand da">Frei zugänglich</span></p>'))
# Zu Gast
h = hole('gast', r'<div><h2>.*?</div></div>')
k = h.index('<div class="slot">')
a, b = h[:k].split('</h2>')
drin('gast', h, nur('start', a + '.</h2>' + BYLINE + f'<p class="lead">{ANGEBOTE["zu-gast"]["kurz"]}</p><p><i>(In Planung)</i></p><p>{ANGEBOTE["zu-gast"]["anlass"]}</p></div>'))
# Essays, Lädely: Titel steht auf der Unterseite schon oben
for sid in ('lesestoff', 'laedeli'):
    h = hole(sid, r'<h2>.*?</h3>')
    a, b = h.split('</h2>')
    drin(sid, h, nur('start', a + '</h2>') + nur('start', b))

# Startseite: Überschriften führen zur Unterseite, dazu am Ende des Abschnitts ein Knopf «… im Detail»
e(f'<h3 class="ab">coachery{P} Alltagszeug</h3>', '<h3 class="ab">Alltagszeug.</h3>' + BYLINE)
for sid, ziel_, was in (('workshops', 'workshops', 'Workshops'), ('fach', 'supervision', 'Supervision'), ('unterwegs', 'unterwegs', 'Unterwägs'), ('coaches', 'coaches', 'Für Coaches'),
                        ('gast', 'zu-gast', 'Zu Gast'), ('lesestoff', 'essays', 'Essays'), ('laedeli', 'laden', 'Lädely')):
    ganzunten(sid, ziel_, was + ' im Detail')
for sid, ziel_ in (('workshops', 'workshops'), ('supervision', 'supervision'), ('unterwegs', 'unterwegs'), ('coaches', 'coaches'), ('gast', 'zu-gast'), ('lesestoff', 'essays'), ('laedeli', 'laden')):
    h = hole(sid, r'<h2[^>]*>.*?</h2>')
    a, b = h.index('>') + 1, h.rindex('</h2>')
    drin(sid, h, f'{h[:a]}<a class="titellink" href="#{ziel_}">{h[a:b]}</a></h2>')

# ---------- Links, Menü, Fusszeile ----------
n = {'#gast': '#zu-gast', '#lesestoff': '#essays', '#laedeli': '#laden'}
for a, b in n.items():
    t = t.replace(f'href="{a}"', f'href="{b}"')
e('<a href="#coaches">Für Coaches</a><a href="#laden">Lädely<span class="punkt">.</span></a><a href="#kontakt">Kontakt</a>',
  '<a href="#coaches">Für Coaches</a><a href="#zu-gast">Zu Gast</a><a href="#essays">Essays</a><a href="#laden">Lädely<span class="punkt">.</span></a><a href="#kontakt">Kontakt</a>')
e('<a href="#start">Nach oben</a>', '<a href="#start" data-oben>Nach oben</a>')
i = t.index('<nav id="nav">')
j = t.index('</nav>', i)
t = t[:i] + re.sub(r'<a href="#([\w-]+)"', r'<a data-n="\1" href="#\1"', t[i:j]) + t[j:]

# ---------- Verhalten ----------
i = t.index('const aktiv=()=>')
j = t.index('\n// jeder Menüpunkt', i)
t = t[:i] + r'''const seiteJetzt=()=>document.body.dataset.seite||'start';
const aktiv=()=>{const zu={fach:'supervision',gast:'zu-gast',lesestoff:'essays',laedeli:'laden'},h=innerHeight*.45,q=$$('main>section[id],footer[id]').filter(x=>x.offsetHeight&&x.getBoundingClientRect().top<h).pop(),s=seiteJetzt(),id=q&&q.id==='kontakt'&&scrollY>40?'kontakt':s!=='start'?s:scrollY>40&&q&&(zu[q.id]||q.id);
 $$('#nav a').forEach(a=>{const an=a.dataset.n===id;a.classList.toggle('jetzt',an);if(an)a.setAttribute('aria-current',s!=='start'?'page':'true');else a.removeAttribute('aria-current');stiftan(a,an)})};''' + t[j:]
e("m=$('#lesestoff h2 .stift').cloneNode(true);const k='nav'+a.getAttribute('href').slice(1)+'-'", "m=$('main .stift').cloneNode(true);const k='nav'+a.dataset.n+'-'")
e("aus=()=>{if(matchMedia('(min-width:1121px)').matches)stiftan(a,false)}", "aus=()=>{if(matchMedia('(min-width:1121px)').matches)stiftan(a,a.classList.contains('jetzt')&&seiteJetzt()!=='start')}")
e("fetch('fonts/", "fetch(document.documentElement.dataset.basis+'fonts/")
e("const BSB=BILD.beisich", r'''// ---- Stühle in Koralle: auf jeder Seite ein ruhiges Bild ----
const korall=t=>t.replace(/var\(--blau\)|#0f505c/g,'#ff8f66').replace(/#5b9aa1|#7cc8c3/g,'#ffd2bf').replace(/#04252b/g,'#b9512b').replace(/#0a434e/g,'#ee7850'),
 // Stuhl mit den Füssen auf y; a dreht ihn nach links (-) oder rechts (+)
 kstuhl=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s}) translate(-100 -298)">${korall(stuhlfein())}</g>`,
 // ein Stuhl, der auf dem Kopf steht
 kkopf=(x,y,s)=>`<g transform="translate(${x} ${y}) rotate(180) scale(${s}) translate(-100 -1)">${korall(stuhlfein())}</g>`,
 // alles, was in einem Seilkreis steht
 imseil=(cx,cy,rx,ry,w,inhalt)=>{const id='se'+gfNr++,r=seilfein(Array.from({length:121},(_,i)=>{const t=-2.2+i/120*Math.PI*2;return[cx+Math.cos(t)*rx,cy+Math.sin(t)*ry]}),w);return r+inhalt+`<clipPath id="${id}"><rect x="${cx-rx-40}" y="${cy}" width="${rx*2+80}" height="${ry+40}"/></clipPath><g clip-path="url(#${id})">${r}</g>`},
 kschatten=(x,y,s=1,f='#083f49')=>`<ellipse cx="${x}" cy="${y-4*s}" rx="${104*s}" ry="${15*s}" fill="${f}" opacity=".09"/>`,
 schuh4=(x,y,s=1)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M-15-30H10V-13C24-11 33-5 33 7H-17V-30Z" fill="#083f49" stroke="#083f49" stroke-width="3" stroke-linejoin="round"/><path d="M-15-22H9M1-9L9-13M7-5L15-10" stroke="#fffaf4" stroke-width="2.6" stroke-linecap="round"/><rect x="-20" y="7" width="56" height="7" rx="3.5" fill="#fffaf4" stroke="#083f49" stroke-width="2"/><g fill="#ff8f66" stroke="#083f49" stroke-width="3"><circle cx="-9" cy="21" r="8"/><circle cx="25" cy="21" r="8"/></g><path d="M34 8L43 15 36 20Z" fill="#ff8f66"/></g>`,
 rollstuhlfrei=(x,y,s)=>`<g transform="translate(${x} ${y}) rotate(-5) scale(${s}) translate(-100 -298)">${schuh4(56,286,.8)}${schuh4(143,286,.8)}${korall(stuhlfein())}${schuh4(20,300)}${schuh4(180,300)}<path d="M-52 96H-8M-78 156H-16M-58 216H-14" fill="none" stroke="#083f49" stroke-width="5" stroke-linecap="round" opacity=".35"/></g>`;
const mini=(l,um=.0)=>l.map(q=>kschatten(q[0],q[1],q[2])).join('')+l.map(q=>kstuhl(...q)).join('');
Object.assign(BILD,{
 'k-workshops':()=>kschatten(284,140,.38)+kstuhl(284,138,.38)+imseil(116,134,108,23,5,kschatten(76,146,.38)+kschatten(156,146,.38)+kstuhl(76,144,.38)+kkopf(156,144,.38)),
 'k-supervision':()=>mini([[160,102,.28],[106,110,.31],[214,110,.31],[40,150,.41],[280,150,.41]]),
 'k-coaching':()=>mini([[104,152,.48],[216,152,.48]]),
 'st-workshops':()=>kschatten(880,400,1.05)+kstuhl(880,398,1.08)+imseil(366,408,346,66,14,kschatten(236,426,1.08)+kschatten(490,426,1.08)+kstuhl(236,424,1.08)+kkopf(490,424,1.08)),
 'st-supervision':()=>mini([[500,262,.64],[326,296,.78],[674,296,.78],[130,406,1.04],[870,406,1.04]]),
 'st-unterwegs':()=>`<g id="rolli">${rollstuhlfrei(310,384,1.2)}</g>`,
 'st-essays':()=>kschatten(280,404,1.25)+kstuhl(280,404,1.3)+[[214,202,132,27,'#083f49'],[224,177,118,25,'#7cc8c3'],[210,153,124,24,'#fffaf4'],[228,131,104,22,'#f3bfb1']].map(([x,y,w,h,f])=>`<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="5" fill="${f}" stroke="#083f49" stroke-width="3"/><path d="M${x+13} ${y+2}V${y+h-2}M${x+21} ${y+2}V${y+h-2}" stroke="${f==='#083f49'?'#ff8f66':'#083f49'}" stroke-width="2.5"/>`).join(''),
 'st-zu-gast':()=>kschatten(470,396,1)+kschatten(830,396,1)+kschatten(650,398,.8)+kstuhl(470,396,1.06)+kstuhl(830,396,1.06)+`<path d="M650 262V388" stroke="#083f49" stroke-width="13"/><path d="M606 394C620 376 680 376 694 394" fill="none" stroke="#083f49" stroke-width="11" stroke-linecap="round"/><ellipse cx="650" cy="256" rx="92" ry="20" fill="#083f49"/><ellipse cx="650" cy="251" rx="92" ry="20" fill="#0f505c"/>`+[[622,1],[678,0]].map(([x,h])=>`<path d="M${x-15} 222H${x+15}L${x+12} 250Q${x} 256 ${x-12} 250Z" fill="${h?'#fffaf4':'#b9e2de'}" stroke="#083f49" stroke-width="2.5"/>`).join(''),
 'st-coaches':()=>{const q=(a,b,c,d,e0,n=50)=>Array.from({length:n+1},(_,i)=>{const t=i/n*Math.PI*2+e0;return[a+Math.cos(t)*c,b+Math.sin(t)*d]});return kschatten(280,404,1.25)+kstuhl(280,404,1.3)+[[226,118,40,86,-1.4],[238,126,44,94,-1.2],[250,120,40,88,-1.5]].map(r=>seilfein(q(...r),13)).join('')+seilfein([[246,210],[252,250],[240,290],[250,326],[244,352]],13)}});
const BSB=BILD.beisich''')
e("{const f=$('.finger');if(f&&!ruhig", "$$('.finger').forEach(f=>{if(!ruhig")
e("{threshold:.45});io.observe(f)}}", "{threshold:.45});io.observe(f)}})")
# Bausteine laufen nur, wenn ihr Element auf der Seite steht
WACHE = [("$('#platte').onclick=", "if($('#platte'))"), ("{const s=$('#zweikarten')", "if($('#zweikarten'))"), ("{const F=[", "if($('#kioskseite'))"), ("{const k=$('#platz')", "if($('#platz'))"),
         ("{const k=$('#shopper')", "if($('#shopper'))"), ("{const k=$('#kassette')", "if($('#kassette'))"), ("{const s=$('#traeger')", "if($('#traeger'))"), ("{const TH=", "if($('.muesterli'))"), ("{const k=$('#kreis')", "if($('#kreis'))")]
for a, w in WACHE:
    e('\n' + a, '\n' + w + a)
i = t.index("// «& allerlei»: kleiner Wegweiser")
j = t.index('\n// ', i + 10)
t = t[:i] + r'''// «& mehr.»: das Seil mit den Zetteln
$$('.tafelwerk').forEach(w=>{let uhr=0;const reihen=()=>[...w.querySelectorAll('.reihe')].filter(x=>x.offsetHeight);
 // Bambeln: jede Reihe hängt an der oberen, der Schwung wandert nach unten und klingt aus
 const schwing=(A=3.2,dauer=4.6)=>{if(ruhig)return;const r=reihen(),h=r.map(x=>x.offsetHeight),n=r.length,t0=performance.now(),lauf=++uhr;const bild=t=>{if(lauf!==uhr)return;const s=(t-t0)/1000;if(s>dauer){r.forEach(x=>x.style.transform='');return}let x=0;const aus=Math.exp(-1.05*s)*Math.min(1,(dauer-s)/1.2);r.forEach((e,i)=>{const a=A*(.35+.65*i/Math.max(1,n-1))*aus*Math.sin(5*s-i*.42);e.style.transform=`translateX(${x.toFixed(2)}px) rotate(${a.toFixed(3)}deg)`;x-=h[i]*Math.sin(a*Math.PI/180)});requestAnimationFrame(bild)};requestAnimationFrame(bild)};
 // Ausrollen: die Höhe wächst, ein Brett nach dem anderen klappt herunter
 const roll=(z,knopf,auf)=>{if(z.dataset.laeuft)return;knopf.setAttribute('aria-expanded',auf);if(ruhig||!z.animate){z.hidden=!auf;return}z.dataset.laeuft=1;uhr++;reihen().forEach(x=>x.style.transform='');z.hidden=false;const H=z.offsetHeight,r=[...z.querySelectorAll('.reihe')].filter(x=>x.offsetHeight),takt=r.length>5?120:190,T=260+r.length*takt;
  r.forEach((x,i)=>x.animate(auf?[{transform:'perspective(900px) rotateX(-96deg)',opacity:0},{opacity:1,offset:.25},{transform:'perspective(900px) rotateX(16deg)',offset:.72},{transform:'none',opacity:1}]:[{transform:'none',opacity:1},{transform:'perspective(900px) rotateX(-96deg)',opacity:0}],{duration:auf?460:240,delay:(auf?i:r.length-1-i)*(auf?takt:70),easing:'cubic-bezier(.3,.7,.4,1)',fill:'backwards'}));
  z.style.overflow='clip';z.style.overflowClipMargin='60px';z.animate([{height:auf?'0px':H+'px'},{height:auf?H+'px':'0px'}],{duration:auf?T:r.length*70+200,easing:auf?'linear':'ease-in'}).onfinish=()=>{z.style.overflow='';delete z.dataset.laeuft;if(!auf)z.hidden=true;schwing(auf?3.4:1.6,auf?5:2.6)}};
 const knoepfe=[...w.querySelectorAll('[aria-controls]')],t=knoepfe[0],r1=document.getElementById(t.getAttribute('aria-controls'));knoepfe.forEach(k=>{const z=document.getElementById(k.getAttribute('aria-controls'));k.onclick=()=>roll(z,k,z.hidden)});
 // «Angebote entdecken» oben rollt die Tafel gleich aus
 if(w.id==='tafelwerk')$$('a[href="#angebote"]').forEach(a=>a.addEventListener('click',()=>{if(r1.hidden)setTimeout(()=>roll(r1,t,true),ruhig?0:650)}));
 if(!ruhig&&'IntersectionObserver'in window){const auto='auto'in w.dataset;if(auto){r1.hidden=true;t.setAttribute('aria-expanded',false)}const io=new IntersectionObserver(l=>{if(l.some(x=>x.isIntersecting)){io.disconnect();auto?setTimeout(()=>{if(r1.hidden)roll(r1,t,true)},280):schwing(4.5,3.6)}},{threshold:.6});io.observe(t)}});
// Mein Raum: den Seilkreis enger und weiter ziehen, das Gesicht verändert sich mit
{const r=$('#raumregler'),s=$('#raumbild');if(r){const mal=()=>{const v=r.value/100,a=118+v*256,h=28+v*70,P=Math.PI,m=v<.16?'oh':v<.34?'zweifel':v<.52?'nachdenklich':v<.76?'ruhig':'freut',ring=(x,z)=>{const p=[];for(let i=0;i<=40;i++){const t=x+(z-x)*i/40;p.push([400+Math.cos(t)*a,474+Math.sin(t)*h])}return W.seil(p,15,1,1)};s.innerHTML=ring(P*.98,P*2.02)+B(200,0,1,W.mensch('nein','ruhe',{m}))+ring(-.06,P+.06)};r.oninput=mal;mal()}}
// Unterwägs: der Stuhl fährt auf Antippen eine Runde
{const b=$('.kopfbild[data-bild="st-unterwegs"]'),r=$('#rolli');if(b&&r&&!ruhig&&r.animate){let faehrt=0;b.style.cursor='pointer';b.onclick=()=>{if(faehrt)return;faehrt=1;r.animate([{transform:'none'},{transform:'translateX(-26px)',offset:.12},{transform:'translateX(900px)',offset:.48},{transform:'translateX(900px)',opacity:0,offset:.49},{transform:'translateX(-900px)',opacity:0,offset:.5},{transform:'translateX(-900px)',opacity:1,offset:.51},{transform:'translateX(14px)',offset:.92},{transform:'none'}],{duration:2600,easing:'ease-in-out'}).onfinish=()=>faehrt=0}}}
// Zwei getrennte Anmeldungen. Entwurf: verschickt und speichert nichts.
$$('.zugangform').forEach(f=>f.onsubmit=e=>{e.preventDefault();f.querySelector('.antwort2').textContent='Entwurf: Hier wird noch nichts verschickt oder gespeichert.'});
$$('[data-oben]').forEach(a=>a.onclick=e=>{e.preventDefault();e.stopPropagation();scrollTo({top:0,behavior:ruhig?'instant':'smooth'})});''' + t[j:]
k = t.rindex('}</script>')
t = t[:k] + r'''
// ---- Seiten ---- In der Vorschau wechselt die Adresse hinter dem #, die fertigen Seiten liegen als eigene Dateien daneben
const SEITEN=''' + repr({s['id']: re.sub(r'<.*?>', '', s['name']) for s in SEITEN}) + r''';
if(!document.body.dataset.fest){const TITEL=document.title;
 const zeigSeite=s=>{document.body.dataset.seite=s;document.body.classList.toggle('unterseite',s!=='start');$$('[data-auf]').forEach(x=>x.hidden=!x.dataset.auf.split(' ').includes(s));document.title=s==='start'?TITEL:SEITEN[s]+' – '+TITEL;aktiv()};
 const geh=erst=>{const h=decodeURIComponent(location.hash.slice(1));if(h==='kiosk')return;if(SEITEN[h]){zeigSeite(h);return scrollTo({top:0,behavior:'instant'})}if(!h||h==='start'){zeigSeite('start');if(!erst)scrollTo({top:0,behavior:'instant'});return}
  const z=document.getElementById(h);if(!z)return zeigSeite('start');const a=z.closest('[data-auf]'),l=a&&a.dataset.auf.split(' ');let s=seiteJetzt();const nurSeite=z.closest('.nur-seite');if(l&&(!l.includes(s)||(nurSeite&&s==='start')))s=nurSeite||!l.includes('start')?l.find(x=>x!=='start'):'start';if(s!==seiteJetzt()||erst)zeigSeite(s);z.scrollIntoView({behavior:erst||ruhig?'instant':'smooth'})};
 addEventListener('hashchange',()=>geh());addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&!a.hasAttribute('data-oben')&&a.getAttribute('href')===location.hash)geh()});document.body.dataset.seite='start';history.scrollRestoration='manual';geh(true);addEventListener('load',()=>setTimeout(()=>geh(true),0))}else{const hoch=document.documentElement.dataset.basis.replace('gemeinsam/','');$$('a[href^="#"]').forEach(a=>{const k=a.getAttribute('href').slice(1);if(SEITEN[k]&&!document.getElementById(k))a.setAttribute('href',hoch+k+'/')});aktiv()}
''' + t[k:]

CSS = '''
/* v30 – Seiten */
[data-auf][hidden]{display:none!important}body:not(.unterseite) .nur-seite,.unterseite .nur-start{display:none!important}
.unterseite .oben45{min-height:0;height:auto;overflow:visible;z-index:9}.einstieg h1{font-size:clamp(34px,4.5vw,67px)!important}.einstieg .fassung{padding-top:clamp(12px,1.2vw,20px)}@media(max-width:600px){.einstieg h1{font-size:min(7.5vw,46px)!important}}.fassung .lead+.lead{margin-top:12px}
.nurton{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.einstiege{overflow:clip}.tafelwerk{width:min(100%,640px);margin:0 auto}.reihe{position:relative;transform-origin:50% 0;will-change:transform}.hangschild{transform-origin:50% 3%}.aufhaenger{display:block;width:100%;height:auto;margin-bottom:-4px;position:relative;z-index:2;pointer-events:none;overflow:visible}.hangschild h2{margin:0;max-width:none;font-size:inherit;letter-spacing:0;line-height:inherit}
.tafel{appearance:none;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:6px 18px;width:100%;margin-top:-10px;padding:clamp(34px,5vw,48px) var(--einzug) clamp(28px,4.4vw,42px);border:0;border-radius:22px;background:#083f49;color:#fffaf4;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;font:inherit}.ttitel{font:800 clamp(31px,5.4vw,58px)/1 Bricolage,sans-serif;letter-spacing:-.042em;text-wrap:balance}.ttitel .punkt{display:inline-block}.thinweis{grid-column:1;font:500 clamp(16px,2vw,19px)/1.4 Figtree,sans-serif;letter-spacing:0;text-wrap:balance}.tafel .mpfeil{grid-column:2;grid-row:1/3}.tafel:focus-visible,.brettli:focus-visible{outline:3px solid #ff8f66;outline-offset:4px}
.mpfeil{display:block;flex:none;width:clamp(46px,6vw,62px);height:auto;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}[aria-expanded=true]>.mpfeil{transform:rotate(180deg)}
.rolle[hidden]{display:none}.rolle ul{list-style:none;margin:0;padding:0}.rolle .reihe{padding-top:19px}
.brettli{appearance:none;position:relative;display:flex;align-items:center;gap:clamp(16px,3.4vw,34px);width:100%;min-height:118px;padding:clamp(22px,3vw,28px) var(--einzug);border:0;border-radius:20px;background:var(--gischt);color:var(--blau);text-align:left;text-decoration:none;cursor:pointer;font:inherit;-webkit-tap-highlight-color:transparent}.haupt2{background:var(--apri)}.haupt3{background:var(--wasser)}
.schlaufe{position:absolute;left:5%;top:-35px;width:22px;height:50px;margin-left:-11px;z-index:2;overflow:visible;pointer-events:none}.schlaufe+.schlaufe{left:95%}.tafelwerk{--einzug:clamp(38px,6.6vw,56px)}.wseite .tafelwerk{--einzug:clamp(38px,3.6vw,50px)}
.bbild{display:block;flex:none;width:clamp(104px,26vw,190px);height:auto;overflow:visible}.btext{display:flex;flex-direction:column;gap:5px;text-wrap:balance}.brettli b{font:800 clamp(24px,4vw,34px)/1.04 Bricolage,sans-serif;letter-spacing:-.036em}.btext>span:not(.punkt),.btext small{font:500 clamp(16px,2vw,18px)/1.36 Figtree,sans-serif;letter-spacing:0}.btext small{font-style:italic}
.schlank{min-height:0;padding:20px var(--einzug) 19px;border-radius:16px}.schlank .btext{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr);align-items:baseline;gap:4px 24px;width:100%}.brettli.schlank b{font-size:clamp(21px,3.2vw,28px)}#rolle2 li:nth-child(3n+2) .schlank{background:var(--apri)}#rolle2 li:nth-child(3n) .schlank{background:var(--puder)}@media(max-width:560px){.schlank{padding-block:17px 16px}.schlank .btext{grid-template-columns:minmax(0,1fr)}}
.undmehr{justify-content:space-between;min-height:104px;background:#fff;box-shadow:inset 0 0 0 3px var(--blau)}.undmehr>span{position:relative;isolation:isolate;font:800 clamp(34px,5.6vw,54px)/1.1 Bricolage,sans-serif;letter-spacing:-.038em}.undmehr .punkt{display:inline-block}.undmehr .stift{transition:fill .25s,fill-opacity .25s}
@media(hover:hover){.undmehr:hover .stift{fill:#7cc8c3;fill-opacity:1}.tafel:hover .mpfeil,.undmehr:hover .mpfeil{transform:translateY(5px)}[aria-expanded=true]:hover>.mpfeil{transform:rotate(180deg) translateY(5px)!important}a.brettli b{transition:color .2s}a.brettli:hover b{text-decoration:underline;text-decoration-color:#ff7d9b;text-decoration-thickness:4px;text-underline-offset:5px}}.undmehr:active .stift{fill:#7cc8c3;fill-opacity:1}
@media(prefers-reduced-motion:no-preference){[aria-expanded=false]>.mpfeil{animation:tippmich 2.8s ease-in-out infinite}@keyframes tippmich{0%,60%,100%{transform:none}72%{transform:translateY(7px)}84%{transform:translateY(-2px)}}}
@media(max-width:560px){a.brettli,.fakt{padding-right:22px!important}}.bildkopf .in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(18px,3vw,50px);align-items:center}.bildkopf svg:not(.stift){display:block;width:100%;height:auto;overflow:visible}.kfrage{margin:clamp(22px,2.6vw,40px) 0 0;font:800 clamp(25px,2.7vw,40px)/1.12 Bricolage,sans-serif;letter-spacing:-.034em;text-wrap:balance}.seitenkopf.bildkopf{padding-bottom:clamp(50px,6vw,90px)}
.wseite .in{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1.05fr);gap:clamp(34px,5vw,90px);align-items:start}.wseite{overflow:clip;scroll-margin-top:10px}.wtext{padding-top:clamp(0px,7vw,110px)}.wgross{margin:0;font:800 clamp(24px,2.3vw,35px)/1.16 Bricolage,sans-serif;letter-spacing:-.032em;text-wrap:pretty}.wtext details.ganz{margin-top:28px}.wseite .tafelwerk{width:100%}.wseite .ttitel{font-size:clamp(28px,3.7vw,52px)}.wseite .thinweis{font-style:normal}.wtext .finger{display:block;width:min(58%,230px);height:auto;margin:0 0 26px}.wtext .querlink{margin-top:18px}.wumgekehrt .wtext{order:2}
.fakt{display:block;cursor:default;min-height:0;padding:28px var(--einzug) 24px}.fakt>b{display:block;font-size:clamp(22px,2vw,28px)}.fakt>span{display:block;margin-top:6px;font-size:clamp(17px,1.3vw,19px);line-height:1.42}.rolle li:nth-child(2) .fakt{background:var(--apri)}.rolle li:nth-child(3) .fakt{background:var(--wasser)}.brettli.anfrage{background:#ff8f66;min-height:0;padding:28px var(--einzug) 24px}.anfrage>span{display:block}.anfrage b{display:block;font-size:clamp(22px,2vw,28px)}.anfrage b+span{display:block;margin-top:5px;font-size:17px;text-decoration:underline;text-underline-offset:.2em}
.etikett>span{position:relative;display:block;width:fit-content;max-width:86%;margin:0 3% 0 auto;padding:20px 24px 13px;border-radius:12px;background:#fffaf4;box-shadow:inset 0 0 0 3px var(--blau);font:800 18px/1.15 Bricolage,sans-serif;letter-spacing:-.02em;text-align:center;text-wrap:balance}.etikett .schlaufe{left:50%}.mname{font:inherit!important;font-weight:700!important;letter-spacing:0!important}.mname:after{content:" ·"}
.byline{margin:8px 0 0;font:700 clamp(20px,1.7vw,26px)/1.2 Bricolage,sans-serif;letter-spacing:-.025em}.seitenkopf .byline{margin-top:12px;font-size:clamp(24px,2.4vw,38px)}.abschluss{margin-top:clamp(34px,3.6vw,56px)}.wtext .punkte{grid-template-columns:minmax(0,1fr)}.wtext .whinweis{margin-top:26px}.kopfbild{max-height:520px}@media(min-width:801px){.seitenkopf.bildkopf h1{font-size:clamp(42px,5.2vw,86px)}}.in.abschluss{display:block!important}.unter .abschluss{padding-bottom:clamp(44px,5vw,80px)}.byline+.lead{margin-top:18px}
#tafel{row-gap:12px}#tafel .thinweis{grid-column:1/-1}#tafel .mpfeil{grid-row:1}.unterseite .gast .in.zwei{display:block}.unterseite .hoeren{width:min(100%,560px);margin-inline:auto}
.probierraum{text-align:center}.probierraum .lead{margin:16px auto 0}.probierraum svg#raumbild{display:block;width:min(100%,720px);height:auto;margin:clamp(6px,1vw,16px) auto 0;overflow:visible}.regler{display:flex;align-items:center;gap:16px;width:min(100%,520px);margin:18px auto 0;font-size:18px}.regler input{flex:1;appearance:none;-webkit-appearance:none;height:48px;margin:0;background:none;cursor:pointer}.regler input::-webkit-slider-runnable-track{height:12px;border-radius:9px;background:repeating-linear-gradient(115deg,#fbf4e4 0 7px,#d3c4a5 7px 9px);box-shadow:0 0 0 2px #c3b393}.regler input::-moz-range-track{height:12px;border-radius:9px;background:repeating-linear-gradient(115deg,#fbf4e4 0 7px,#d3c4a5 7px 9px);box-shadow:0 0 0 2px #c3b393}.regler input::-webkit-slider-thumb{-webkit-appearance:none;width:44px;height:44px;margin-top:-16px;border:4px solid var(--blau);border-radius:50%;background:#ff8f66}.regler input::-moz-range-thumb{width:36px;height:36px;border:4px solid var(--blau);border-radius:50%;background:#ff8f66}.regler input:focus-visible{outline:3px solid var(--blau);outline-offset:4px;border-radius:30px}
.weitere .chat{margin-top:0}
@supports((-webkit-background-clip:text) or (background-clip:text)){.uepunkte{background:linear-gradient(#ff8f66 0 31%,var(--blau) 31%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}@media(forced-colors:active){.uepunkte{background:none;-webkit-text-fill-color:currentColor}}
.titellink{color:inherit;text-decoration:none}.titellink:focus-visible{outline:3px solid var(--blau);outline-offset:6px;border-radius:8px}.titellink .stift{transition:fill .25s,fill-opacity .25s}@media(hover:hover){.titellink:hover .stift{fill:#7cc8c3;fill-opacity:1}}

@media(max-width:1100px){}@media(max-width:800px){.bildkopf .in,.wseite .in{grid-template-columns:minmax(0,1fr)}.wtext{padding-top:0}.wumgekehrt .wtext{order:0}.kfrage{margin-top:20px}.fassung .lead,.lead{font-size:17px}}@media(max-width:340px){.wseite .ttitel{font-size:24px}.wseite .mpfeil{width:38px}.wseite .tafel{column-gap:10px}.bbild{width:84px}.brettli{gap:12px}.tafelwerk{--einzug:32px!important}.brettli b{font-size:21px}}
.einstiege .lead{margin-top:18px}.einstiege .lead+.lead{margin-top:4px}
.kacheln{display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.3vw,20px);margin-top:clamp(28px,3.4vw,52px)}.kachel{grid-column:span 3;display:flex;flex-direction:column;gap:6px;min-height:200px;padding:clamp(20px,1.8vw,28px);border-radius:28px;color:var(--blau);text-decoration:none;transition:transform .2s cubic-bezier(.3,1.5,.5,1)}.kachel:nth-child(n+5){grid-column:span 4}.kachel b,.vorschau b{font:800 clamp(23px,2vw,31px)/1.06 Bricolage,sans-serif;letter-spacing:-.035em}.kachel.apri,.seitenkopf.apri{background:var(--apri)}
.staende{display:flex;flex-wrap:wrap;gap:6px;margin-top:auto;padding-top:16px}.stand{display:inline-flex;align-items:center;gap:7px;font:700 15px/1.25 Figtree,sans-serif;letter-spacing:0;padding:5px 12px 6px;border-radius:99px;background:#fffaf4;color:var(--blau);box-shadow:inset 0 0 0 1.5px #083f4933}.stand::before{content:"";flex:none;width:10px;height:10px;border-radius:50%;box-sizing:border-box;border:2px solid var(--blau)}.stand.da::before{background:var(--blau)}.stand.anfrage::before{background:#ff8f66;border-color:#ff8f66}.stand.idee{box-shadow:none;outline:1.5px dashed #083f4980;outline-offset:-1.5px}.stand+.stand{margin-left:0}
@media(hover:hover){.kachel:hover,.vorschau:hover{transform:translateY(-4px)}}.kachel:focus-visible,.vorschau:focus-visible{outline:3px solid var(--blau);outline-offset:3px}
.vorschauen{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,22px);margin-top:clamp(36px,4vw,60px)}.vorschau{display:flex;flex-direction:column;gap:6px;padding:clamp(20px,1.8vw,28px);border-radius:28px;background:var(--gischt);color:var(--blau);text-decoration:none;transition:transform .2s cubic-bezier(.3,1.5,.5,1)}
'''+''.join(f'.unterseite[data-seite={s["id"]}] .oben45{{background:var(--{s["farbe"]})!important}}' for s in SEITEN)+'''
.kopfstand{margin:24px 0 0}.kopfstand .stand{margin-right:6px}.angebot.allein{grid-template-columns:minmax(0,1fr)}.allein .fakten{max-width:980px}
.zurseite{margin-top:24px}.zurseite .btn{margin:0}
.seitenkopf{padding-block:clamp(38px,5vw,80px) clamp(44px,5.4vw,84px)}.seitenkopf h1{display:block;min-height:0;margin:0;font-size:clamp(42px,7vw,108px);line-height:1;letter-spacing:-.045em;text-align:left;text-wrap:balance}.seitenkopf h1 span{max-width:none}.seitenkopf .lead{margin-top:clamp(20px,2.2vw,34px);font-size:clamp(21px,2.1vw,30px)}
.sprung{list-style:none;margin:clamp(24px,2.6vw,38px) 0 0;padding:0;display:grid;gap:10px}.sprung li{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}.sprung a{color:inherit;font:700 clamp(19px,1.6vw,23px)/1.3 Bricolage,sans-serif;letter-spacing:-.02em;text-underline-offset:.2em;padding:6px 0}
.angebot{display:grid;grid-template-columns:minmax(0,.85fr) minmax(0,1.15fr);gap:clamp(20px,4vw,70px);align-items:start;scroll-margin-top:24px}.angebot+.angebot{margin-top:clamp(50px,6vw,96px);padding-top:clamp(50px,6vw,96px);border-top:3px solid #083f4922}.angebot h2{margin-top:0;font-size:clamp(32px,4vw,62px);line-height:1;hyphens:manual}.azusatz{margin-top:12px;font:700 clamp(19px,1.7vw,25px)/1.25 Bricolage,sans-serif;letter-spacing:-.02em}
.fakten{margin:0;display:grid}.fakten>div{display:grid;grid-template-columns:118px minmax(0,1fr);gap:6px 20px;padding:16px 0;border-top:1.5px solid #083f4926}.fakten>div:first-child{border-top:0;padding-top:0}.fakten dt{font:700 17px/1.45 Bricolage,sans-serif;letter-spacing:-.01em}.fakten dd{margin:0;font-size:clamp(17px,1.35vw,19px);line-height:1.45;color:var(--blau)}.fakten .btn{margin:0 18px 8px 0}.fakten .adresse{display:inline-block;color:inherit;padding:10px 0;text-underline-offset:.2em}.fakten .tv{display:block;margin:0}.fakten .stand{margin:0 6px 6px 0}
.amehr{grid-column:1/-1}.amehr h3{margin:0 0 16px;font-size:clamp(23px,2vw,31px);letter-spacing:-.03em}.punkte{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 clamp(20px,4vw,70px)}.punkte li{position:relative;padding:12px 0 12px 26px;border-top:1.5px solid #083f4926;font-size:clamp(17px,1.35vw,19px);line-height:1.35}.punkte li::before{content:"";position:absolute;left:2px;top:1.15em;width:11px;height:11px;border-radius:50%;background:#ff8f66}
.modelle{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(12px,1.4vw,22px)}.modelle>div{background:var(--gischt);border-radius:24px;padding:22px 24px}.modelle b{font:800 clamp(21px,1.8vw,27px)/1.1 Bricolage,sans-serif;letter-spacing:-.03em}.modelle p{margin:8px 0 0}.angebot>.tv,.angebot>.querlink{grid-column:1/-1}.querlink{margin:0}.querlink a{color:inherit;font-weight:600;text-underline-offset:.2em;display:inline-block;padding:8px 0}
.karteifakten{margin-top:26px;scroll-margin-top:30px}.mit .karteifakten{grid-column:1/-1}.freiwerk{margin:16px 0 0}.seilsatz{font:800 clamp(25px,2.7vw,40px)/1.12 Bricolage,sans-serif;letter-spacing:-.03em;margin:0 0 24px}
.zugaenge{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(14px,1.8vw,28px)}.zugang .zugangform{margin:0;padding:clamp(22px,2.4vw,38px);border-radius:30px;background:#fffaf4;display:flex;flex-direction:column;align-items:flex-start;gap:14px}.zugang .frei{background:none;box-shadow:inset 0 0 0 2.5px var(--blau)}.zugangform h3{margin:0;font-size:clamp(24px,2.1vw,33px);letter-spacing:-.03em}.zugangform p{margin:0}.zugangform label{display:block;width:100%;font:600 17px/1.35 Figtree,sans-serif;letter-spacing:0}.zugangform input{display:block;width:100%;height:56px;margin-top:8px;padding:0 18px;border:3px solid var(--blau);border-radius:16px;background:#fff;font:500 18px/1 Figtree,sans-serif}.unterseite #supervision .zwei{grid-template-columns:minmax(0,1fr)}.unterseite #traeger{width:min(100%,620px);margin-inline:auto}.zugangform .btn{margin:0}.antwort2:empty{display:none}
@media(max-width:1000px){.kachel,.kachel:nth-child(n+5){grid-column:span 6;min-height:170px}.kachel:last-child{grid-column:1/-1}}
@media(max-width:800px){.angebot,.vorschauen,.modelle,.zugaenge,.punkte{grid-template-columns:minmax(0,1fr)}}
@media(max-width:560px){.kachel,.kachel:nth-child(n+5){grid-column:1/-1;min-height:0}.fakten>div{grid-template-columns:minmax(0,1fr)}.staende{padding-top:12px}}
'''
i = t.index('</style>')
t = t[:i] + CSS + t[i:]
for _a, _b in (('#d3b078', '#c3b393'), ('#d9bb88', '#d3c4a5'), ('#fbeccd', '#fbf4e4'), ('#c79f62', '#bfae8d'), ('#8a6431', '#b3a486'), ('#dcb878', '#fbf4e4'), ('#a87b3e', '#cdbd9c'), ('--seil:#fff1d2', '--seil:#fdf6e8')):
    t = t.replace(_a, _b)
open(O + 'badi-v39.html', 'w').write(re.sub(r'<!--/?(?:auf|nur)(?::[\w,-]+)?-->', '', t))

# ---------- Die echten Seiten ----------
Z = O + 'badi-v39/'
G = Z + 'gemeinsam/'
for d in ('fonts', 'bilder', 'ton'):
    os.makedirs(G + d, exist_ok=True)
for f in ('fonts/bricolage-grotesque.woff2', 'fonts/figtree.woff2', 'bilder/siebkorn.webp', 'bilder/valentin-badi.webp', 'ton/platte.mp3'):
    shutil.copy(O + f, G + f)
shutil.copytree(O + 'icons-stuhl-v9', G + 'icons', dirs_exist_ok=True)
i = t.index('<style>')
j = t.index('</style>', i)
open(G + 'coachery.css', 'w').write(t[i + 7:j].strip() + '\n')
body = t[t.index('</head>') + 7:]
a = body.rindex('<script>{')
b = body.index('</script>', a)
open(G + 'coachery.js', 'w').write(body[a + 8:b] + '\n')
body = body[:a] + '<script src="@@gemeinsam/coachery.js"></script>' + body[b + 9:]
wem = {}


def seite(s, name, text):
    h = re.sub(r'<!--auf:([\w,-]+)-->(.*?)<!--/auf-->', lambda m: m[2] if s in m[1].split(',') else '', body, flags=re.S)
    weg = 'seite' if s == 'start' else 'start'
    h = re.sub(rf'<!--nur:{weg}-->.*?<!--/nur-->', '', h, flags=re.S)
    h = re.sub(r'<!--/?nur(?::\w+)?-->', '', h)
    h = re.sub(r' data-auf="[^"]*"', '', h)
    if s != 'laden':
        i = h.index('<main id="kioskseite"')
        h = h[:i] + h[h.index('</main>', i) + 7:]
    return h


roh = {s: seite(s, '', '') for s in ['start'] + IDS}
for s, h in roh.items():
    for k in re.findall(r' id="([^"]+)"', h):
        wem.setdefault(k, []).append(s)
anz = {s['id']: s for s in SEITEN}
for s, h in roh.items():
    hoch = '' if s == 'start' else '../'
    heim = './' if s == 'start' else '../'

    def ziel(m):
        k = m[1]
        if k in IDS:
            return f'href="{hoch}{k}/"'
        if k == 'kiosk':
            return 'href="#kiosk"' if s == 'laden' else f'href="{hoch}laden/#kiosk"'
        if k == 'start' or s in wem.get(k, []):
            return m[0]
        w = [x for x in wem[k] if x != 'start'] or ['start']
        return f'href="{heim if w[0] == "start" else hoch + w[0] + "/"}#{k}"'
    h = re.sub(r'href="#([\w-]+)"', ziel, h)
    h = h.replace('<a class="logo" href="#start"', f'<a class="logo" href="{heim}"')
    h = re.sub(r'(src=")(bilder|ton)/', rf'\1@@gemeinsam/\2/', h).replace('@@', hoch)
    o = anz.get(s)
    titel = 'coachery. – Workshops, systemische Supervision &amp; natürlich Coaching' if not o else re.sub(r'<.*?>', '', o['name']) + ' – coachery.'
    txt = 'Ein Ort für Begegnung, Austausch und persönliche wie professionelle Entwicklung.' if not o else o['text']
    kopf = (f'<!DOCTYPE html>\n<html lang="de-CH" data-basis="{hoch}gemeinsam/"><head><meta charset="utf-8">\n<title>{titel}</title>\n<meta name="description" content="{txt}">\n<meta property="og:title" content="{titel}">\n<meta property="og:description" content="{txt}">\n<meta property="og:type" content="website">\n'
            f'<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex">\n<link rel="icon" href="{hoch}gemeinsam/icons/favicon.ico" sizes="16x16 32x32 48x48"><link rel="icon" href="{hoch}gemeinsam/icons/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="{hoch}gemeinsam/icons/apple-touch-icon.png">\n'
            f'<link rel="stylesheet" href="{hoch}gemeinsam/coachery.css"></head>')
    h = re.sub(r'^\s*<body[^>]*>', '', h, count=1)
    assert '<body' not in h[:200]
    d = Z if s == 'start' else Z + s + '/'
    os.makedirs(d, exist_ok=True)
    open(d + 'index.html', 'w').write(kopf + f'<body data-fest="1" data-seite="{s}"' + ('' if s == 'start' else ' class="unterseite"') + '>' + h.replace('<body>', ''))
print('fertig', len(t), {s: len(h) for s, h in roh.items()})
