# Baut Badi v50: eine Vorschau-Datei (badi-v50.html) und die echten Seiten als Ordner (badi-v50/workshops/index.html …)
import os, re, shutil, sys
from urllib.parse import quote
H = os.path.dirname(os.path.abspath(__file__)) + '/'
sys.path.insert(0, H)
import ichkontakt
import moebel
import regal
from angebote import ANGEBOTE, SEITEN, MAIL, P, ZETTEL, HAUPT
O = H + '../'
t = open(O + 'badi-v29.html').read()
IDS = [s['id'] for s in SEITEN]
STRICH = '''<svg class="stift" viewBox="0 -50 434 100" preserveAspectRatio="none" aria-hidden="true"><mask id="s1721" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z1" pathLength="1" d="M-21.0 7.2L-5.0 7.2L69.0 3.5L143.0 0.3L217.0 -2.5L291.0 -4.7L365.0 -6.5L439.0 -7.8L455.0 -7.8"/></mask><mask id="s1722" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z2" pathLength="1" d="M449.9 -0.8L433.9 -0.8L372.6 3.5L311.4 7.7L250.1 11.8L188.8 15.8L127.6 19.7L66.3 23.6L50.3 23.6"/></mask><mask id="s1723" maskUnits="userSpaceOnUse" x="-40" y="-90" width="514" height="190"><path class="z3" pathLength="1" d="M52.3 27.1L68.3 27.1L104.3 26.4L140.3 26.0L176.3 25.8L212.3 25.8L248.3 26.0L284.3 26.4L300.3 26.4"/></mask><path mask="url(#s1721)" d="M32.2 -7.6L63.9 -9.6L67.4 -8.3L95.6 -10.7L99.1 -9.4L127.4 -11.4L159.1 -12.6L190.8 -14.3L222.5 -15.9L254.2 -16.8L285.9 -17.4L317.6 -18.4L349.4 -20.0L381.1 -21.4L412.8 -21.9L439.5 -21.6Q444.5 -21.6 442.6 -17.0L436.2 -1.9Q433.5 4.6 426.5 4.7L401.8 5.3L370.1 6.9L338.4 8.3L306.6 9.0L274.9 9.3L246.7 8.8L243.2 10.1L215.0 10.3L211.5 11.6L179.8 12.9L148.1 13.5L116.4 13.6L84.6 14.2L52.9 15.8L21.2 17.7L-5.5 19.0Q-10.5 19.2 -8.4 14.6L-2.4 1.4Q0.5 -5.0 7.5 -5.5Z"/><path mask="url(#s1722)" d="M105.2 10.4L138.6 7.8L142.1 9.1L172.1 5.7L205.5 2.8L209.0 4.1L238.9 0.1L272.3 -1.4L305.7 -2.4L339.1 -4.7L372.6 -7.8L406.0 -10.1L434.4 -11.7Q439.4 -12.0 437.2 -7.5L431.4 4.7Q428.4 11.0 421.4 11.6L395.0 14.0L361.6 16.7L328.1 18.0L298.2 17.9L294.7 19.2L261.3 21.7L227.9 24.5L194.5 26.5L161.1 28.1L131.1 29.3L127.6 30.6L94.2 33.3L65.8 34.3Q60.8 34.5 63.2 30.1L68.5 20.2Q71.8 14.1 78.8 13.3Z"/><path mask="url(#s1723)" d="M109.8 17.2L145.8 14.7L149.3 16.0L181.8 16.3L217.8 15.8L221.3 17.1L253.8 17.0L284.8 16.1Q289.8 15.9 287.5 20.4L282.0 31.2Q278.8 37.5 271.8 37.2L242.8 36.2L206.8 36.0L174.3 33.7L170.8 35.0L138.3 34.2L134.8 35.5L98.8 36.4L67.8 36.1Q62.8 36.0 65.4 31.8L70.1 24.3Q73.8 18.3 80.8 18.1Z"/></svg>'''
STRICH2 = '''<svg class="stift" viewBox="0 -50 249 100" preserveAspectRatio="none" aria-hidden="true"><mask id="s1731" maskUnits="userSpaceOnUse" x="-40" y="-90" width="329" height="190"><path class="z1" pathLength="1" d="M-21.0 4.1L-5.0 4.1L38.2 0.5L81.3 -2.3L124.5 -4.1L167.7 -5.1L210.8 -5.2L254.0 -4.5L270.0 -4.5"/></mask><mask id="s1732" maskUnits="userSpaceOnUse" x="-40" y="-90" width="329" height="190"><path class="z2" pathLength="1" d="M258.9 2.5L242.9 2.5L209.7 4.6L176.5 7.2L143.3 10.3L110.0 13.7L76.8 17.7L43.6 22.1L27.6 22.1"/></mask><path mask="url(#s1731)" d="M32.9 -10.3L65.2 -13.3L68.7 -12.0L97.6 -16.5L101.1 -15.2L130.0 -17.3L162.4 -19.0L194.8 -20.0L227.1 -18.3L254.5 -17.7Q259.5 -17.6 257.6 -12.9L251.2 2.5Q248.5 9.0 241.5 8.7L216.1 8.0L183.7 7.1L154.9 7.6L151.4 8.9L119.0 10.2L90.1 9.5L86.6 10.8L54.2 12.8L21.9 13.8L-5.5 14.6Q-10.5 14.8 -8.4 10.3L-2.5 -2.1Q0.5 -8.5 7.5 -8.9Z"/><path mask="url(#s1732)" d="M82.3 5.7L115.5 1.9L119.0 3.2L148.8 -2.2L182.0 -3.5L185.5 -2.2L215.2 -6.8L243.5 -8.9Q248.4 -9.2 246.3 -4.7L240.4 8.1Q237.4 14.4 230.5 15.0L204.2 17.3L174.5 17.4L171.0 18.7L137.8 21.2L108.0 24.0L104.5 25.3L71.3 28.6L43.0 32.8Q38.1 33.5 40.4 29.1L45.8 18.9Q49.1 12.7 55.9 11.2Z"/></svg>'''

STRICH3 = '''<svg class="stift" viewBox="0 -50 375 100" preserveAspectRatio="none" aria-hidden="true"><mask id="s1841" maskUnits="userSpaceOnUse" x="-40" y="-90" width="455" height="190"><path class="z1" pathLength="1" d="M-21.0 6.2L-5.0 6.2L59.2 2.5L123.3 -0.7L187.5 -3.1L251.7 -5.0L315.8 -6.2L380.0 -6.7L396.0 -6.7"/></mask><mask id="s1842" maskUnits="userSpaceOnUse" x="-40" y="-90" width="455" height="190"><path class="z2" pathLength="1" d="M376.0 0.3L360.0 0.3L306.3 4.5L252.6 8.7L198.9 12.6L145.2 16.3L91.5 19.8L37.8 23.1L21.8 23.1"/></mask><mask id="s1843" maskUnits="userSpaceOnUse" x="-40" y="-90" width="455" height="190"><path class="z3" pathLength="1" d="M23.8 26.6L39.8 26.6L66.0 25.2L92.2 24.1L118.4 23.2L144.6 22.6L170.8 22.2L197.0 22.0L213.0 22.0"/></mask><path mask="url(#s1841)" d="M32.6 -8.2L64.7 -10.2L96.7 -12.5L100.2 -11.2L128.8 -13.8L160.9 -14.4L193.0 -15.8L225.1 -18.0L257.2 -19.5L289.2 -19.7L321.3 -19.8L324.8 -18.5L353.4 -20.4L380.5 -20.9Q385.5 -20.9 383.6 -16.3L377.1 0.1Q374.5 6.7 367.5 6.6L342.4 6.2L310.3 6.3L278.2 7.7L246.2 9.4L217.6 9.0L214.1 10.3L182.0 10.6L149.9 11.7L121.3 12.1L117.8 13.4L85.8 14.5L53.7 14.8L21.6 15.8L-5.5 17.8Q-10.5 18.2 -8.5 13.6L-2.3 -0.6Q0.5 -7.0 7.5 -7.3Z"/><path mask="url(#s1842)" d="M75.5 9.4L107.7 8.1L139.9 5.8L172.2 3.1L175.7 4.4L204.4 1.4L207.9 2.7L236.6 -0.4L268.8 -3.8L301.1 -7.3L333.3 -9.4L360.5 -11.3Q365.5 -11.6 363.3 -7.1L357.6 4.8Q354.5 11.1 347.6 12.0L322.3 15.0L290.1 17.7L257.8 19.7L229.1 21.3L225.6 22.6L193.4 25.2L164.7 25.0L161.2 26.3L128.9 27.4L96.7 29.8L64.5 31.8L37.3 32.7Q32.3 32.9 34.6 28.5L40.0 18.0Q43.3 11.8 50.2 11.3Z"/><path mask="url(#s1843)" d="M71.5 16.5L97.7 14.7L101.2 16.0L123.9 12.6L127.4 13.9L150.1 12.3L176.3 11.3L197.5 12.8Q202.5 13.1 199.9 17.4L195.1 25.3Q191.5 31.3 184.5 31.5L165.3 32.0L142.6 30.4L139.1 31.7L116.4 33.0L112.9 34.3L86.7 34.2L60.5 35.0L39.3 34.6Q34.3 34.5 37.0 30.3L41.4 23.5Q45.3 17.6 52.3 17.4Z"/></svg>'''

def e(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:100])
    t = t.replace(a, b)


def text(v):
    """Text, Vorschlag oder Platzhalter"""
    return f'<span class="tv"><small>{v[7:]}</small></span>' if v.startswith('OFFEN: ') else v


def status(o):
    return ''.join(f'<span class="stand {a}">{x}</span>' for a, x in [o['status']] + ([o['status2']] if 'status2' in o else []))


def fakten(o):
    z = [('Anlass', text(o['anlass'])), ('Zielgruppe', text(o['ziel'])), ('Ablauf', text(o['ablauf'])), ('Status', status(o))]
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


e('<title>Coachery Badi v29</title>', '<title>Coachery Badi v50</title>')
e('<html lang="de-CH">', '<html lang="de-CH" data-basis="">')

e('<section class="band fach gischt" id="fachbegleitung">', '<section class="band fach gischt" id="fach">')

# ---------- Startseite oben ----------
i = t.index('<div class="gr mitallerlei">')
j = t.index('</div><div class="aktion">', i)
t = t[:i] + '<p class="lead">Ein Ort für Begegnung, Austausch und persönliche wie professionelle Entwicklung.</p><p class="lead">Hier wird gelacht, gefragt &amp; nachgefragt, zugehört und Wissen geteilt.</p></div>' + t[j:]
i = t.index('<h1><span class="rundums">')
j = t.index('</h1>', i)
t = t[:i] + '<h1><span class="rundums">Workshops,</span> <span class="rundums">systemische Supervision</span> <span class="rundums">&amp; <span class="schraeg">nat<span class="uepunkte">ü</span>rlich</span> <span class="m">' + STRICH + 'Coaching</span>.</span>' + t[j:]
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
def raum(seite, inhalt, farbe='t-creme', kennung=''):
    """ein Abschnitt der Detailseite, in dem ein Möbel steht"""
    return marke(seite, f'<section class="band {farbe} moebelraum"{f' id="{kennung}"' if kennung else ""} data-auf="{seite}"><div class="in">{inhalt}</div></section>')


def satz(k):
    a = ANGEBOTE[k]['anlass']
    return f'<p class="tv"><small>{a[7:]}</small></p>' if a.startswith('OFFEN: ') else f'<p class="wgross">{a}</p>'


LICHT = '<svg class="at-licht" data-bild="regallicht" viewBox="0 0 900 700" aria-hidden="true"></svg>'
SKALA = '<div class="skala"><svg data-bild="skala" viewBox="0 0 2000 112" role="img" aria-label="Ein Skalierungsseil liegt in einer Linie am Boden, man sieht einen Ausschnitt der Zahlen von 0 bis 10"></svg></div>'
HEIMWEG = '<a class="heimweg" href="#start" data-zurueck><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12H5M11 5L4 12L11 19"/></svg><span>Zurück</span></a>'
BYLINE = f'<p class="byline">by coachery{P}</p>'

# ---------- Seitenköpfe ----------
stift = re.search(r'<svg class="stift".*?</svg>', t[t.index('id="lesestoff"'):], re.S)[0]
koepfe = ''
for s in SEITEN:
    k = re.sub(r'(id="|url\(#)', r'\g<1>kopf-' + s['id'] + '-', stift)
    titel = re.sub(r'\{(.*?)\}', lambda m: f'<span class="m">{k}{m[1]}</span>', s['titel'])
    b = s['bild']
    koepfe += marke(s['id'], f'<section class="band seitenkopf bildkopf {s["farbe"]}" id="kopf-{s["id"]}" data-auf="{s["id"]}">{LICHT if "skala" in s or "licht" in s else ""}<div class="in"><div>' + (f'<p class="kfrage kopfoben">{s["oben"]}</p>' if 'oben' in s else '') + f'<h1>{titel}</h1>{BYLINE if "by" in s else ""}' + (f'<p class="lead">{s["lead"]}</p>' if 'lead' in s else '') + (f'<p class="kfrage">{s["frage"]}</p>' if 'frage' in s else '') + (f'<p class="kdazu">{s["dazu"]}</p>' if 'dazu' in s else '') + s.get('unten', '') + f'</div><svg data-bild="{b[0]}" class="kopfbild" viewBox="{b[1]}" role="img" aria-label="{b[2]}"></svg></div>{SKALA if "skala" in s else ""}</section>')


def band(seite, h, farbe='t-creme'):
    return marke(seite, f'<section class="band {farbe} angebote" data-auf="{seite}"><div class="in">{h}</div></section>')


FREI = ('<section class="band himmel zugang" id="zugang" data-auf="coaches"><div class="in"><div class="zugaenge"><form class="zugangform"><h3>Zugang zum Werkzeugkasten</h3><p><i>(Kostenlos. Mit deiner E-Mail-Adresse öffnest du die ganze Sammlung, merkst dir Favoriten und reichst eigene Methoden ein. Ich brauche sie nur für deinen Zugang.)</i></p>'
        '<label>E-Mail-Adresse<input type="email" name="zugang" id="zugangmail" autocomplete="email" required></label><button class="btn">Zugang anfragen</button><p class="antwort2" role="status"></p></form>'
        '<form class="zugangform frei"><h3>Angebotsinfos, freiwillig</h3><p><i>(Hin und wieder eine Nachricht zu neuen Werkzeugen und Angeboten. Unabhängig vom Zugang, abbestellen geht jederzeit.)</i></p>'
        '<label>E-Mail-Adresse<input type="email" name="infos" id="infosmail" autocomplete="email" required></label><button class="btn hohl">Infos abonnieren</button><p class="antwort2" role="status"></p></form></div></div></section>')
extra = {
    'supervision': raum('supervision', moebel.kartei(('fachbegleitung', 'systemische-supervision'), 'Supervision &amp; Fachbegleitung')),
    'unterwegs': raum('unterwegs', moebel.wegweiser(('sozialberatung', 'schulbesuche', 'im-wald')), kennung='wohin'),
    'coaches': raum('coaches', f'<div class="pl-paar"><div>{satz("werkzeugkasten")}{regal.wege()}</div>{moebel.kommode("werkzeugkasten")}</div><svg class="at-pflanze" data-bild="pflanze" viewBox="-70 -190 140 196" aria-hidden="true"></svg>', 'at-wand at-raum', 'werkzeuge') + marke('coaches', regal.html(STRICH3)),
    'zu-gast': raum('zu-gast', moebel.plattenstaender('zu-gast') + f'<div class="pl-paar pl-angaben"><div>{satz("zu-gast")}</div><div>{moebel.angaben("zu-gast", (ANGEBOTE["zu-gast"]["liste"],), False)}</div></div>', kennung='plattenstaender'),
    'laden': band('laden', angebot('laden')),
    'ueber-mich': marke('ueber-mich', ichkontakt.ueber()),
    'kontakt': marke('kontakt', ichkontakt.kontakt()),
}
e('Dieser Workshop unterstützt Ihr Team dabei', 'Dieser Workshop unterstützt euer Team dabei')
e('Mit drei einfachen Tools erkunden Sie, wie Sie bewusst wählen, bei sich bleiben und Ihrem Gegenüber zugewandt begegnen können.', 'Mit drei einfachen Tools erkundet ihr, wie ihr bewusst wählt, bei euch bleibt und eurem Gegenüber zugewandt begegnen könnt.')
e('Ihr Team erkundet, wie es', 'Euer Team erkundet, wie es')
_i = t.index('<article class="mit t-creme" id="grenzen">')
_finger = re.search(r'<svg class="finger".*?</svg>', t[_i:], re.S)[0]
_leer = re.findall(r'<article class="leer">.*?</article>', t[_i:], re.S)[:2]
_inputs = re.search(r'<div class="inputs">.*?</details></div>', t[_i:], re.S)[0]
# Startseite: nur die zwei Haupt-Workshops, alles Weitere steht auf der Detailseite
for h in _leer + [_inputs]:
    e(h, '')
extra['workshops'] = (raum('workshops', '<div class="fb-tisch">' + moebel.faltblatt('bei-sich-bleiben', '<svg data-bild="f-beisich" viewBox="90 0 620 580" aria-hidden="true"></svg>')
    + moebel.faltblatt('umgang-mit-scham', _finger, um=True) + '</div>', 'wasser', 'faltblaetter') + marke('workshops',
    '<section class="band puder probierraum" data-auf="workshops"><div class="in"><h2>Mein Raum</h2><p class="lead"><i>(Mit einem Seil legst du deinen eigenen Raum. Wie viel Platz brauchst du?)</i></p>'
    '<svg id="raumbild" viewBox="0 0 800 590" role="img" aria-label="Eine Figur steht in ihrem Seilkreis"></svg><label class="regler"><span><i>(eng)</i></span><input type="range" id="raumregler" min="0" max="100" value="34" aria-label="Grösse des Seilkreises"><span><i>(weit)</i></span></label></div></section>')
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
    vor = {'workshops': extra['workshops'], 'raum': extra['coaches'], 'supervision': extra['supervision'], 'unterwegs': extra['unterwegs'], 'gast': extra['zu-gast'], }.get(sid, '')
    nach = {'ich': extra['ueber-mich'] + extra['kontakt'], 'raum': marke('coaches', regal.gemeinschaft() + FREI), 'laedeli': extra['laden']}.get(sid, '')
    t = t[:a] + vor + marke(wo, h) + nach + t[b:]
t = t.replace('<main>', '<main>' + marke('start', einstiege) + koepfe, 1)
t = t.replace('</main>', nur('seite', HEIMWEG) + '</main>', 1)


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


def ganzunten(sid, seite, was, dazu=''):
    """Startseite: der Knopf zur Detailseite steht immer ganz am Schluss eines Abschnitts"""
    global t
    i = t.index('</section>', re.compile(rf'<section[^>]*id="{sid}"').search(t, m0).start())
    t = t[:i] + nur('start', f'<div class="in abschluss"><a class="btn" href="#{seite}">{was}</a>{dazu}</div>') + t[i:]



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
u = SEITEN[IDS.index('unterwegs')]
k = h.index('<h3 class="uz">')
neu = h[:k] + f'<p class="lead ortzeile">{u["lead"]}</p><p class="gross">{u["frage"]}</p><p class="kdazu">{u["dazu"]}</p>' + '<div class="vorschauen">' + ''.join(vorschau(x) for x in ('sozialberatung', 'schulbesuche', 'im-wald')) + '</div></div>'
drin('unterwegs', h, nur('start', neu) + nur('seite', '<div class="in waldfrage"><p class="kfrage">Wenn dein Körper sprechen könnte: Was würde er dir heute sagen?</p></div>'))
# Coaches
h = hole('coaches', r'<div><h2 class="marke">.*?</a></div>')
drin('coaches', h, h.replace('<p class="tv"><small>Beschreibung, 2 bis 3 Sätze</small></p>', f'<p class="lead">{ANGEBOTE["werkzeugkasten"]["ablauf"]}</p>').replace('<a class="btn" href="#laedeli">Zeugs für Coaches</a>', ''))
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

h = hole('lesestoff', r'<p class="tv "><small>Themen')
drin('lesestoff', h, nur('seite', f'<div class="essayangaben">{satz("essays")}{moebel.angaben("essays", (), False)}</div>') + h)
# Lädely: die Fragen sind für alle, erst das Regal darunter ist Zeugs für Coaches
drin('laedeli', 'uz">Zeugs für Coaches</h3>', 'uz">' + ANGEBOTE['laden']['kurz'] + '</h3>')
h = hole('laedeli', r'<p class="tv lead"><small>Untertitel, 1 Zeile</small>.*?</p>')
drin('laedeli', h, '')
drin('laedeli', '<div class="brett leer">', '<div class="zeugstitel" id="zeugs"><h3 class="ab">Zeugs für Coaches</h3><p><i>(Werkzeuge für Menschen, die mit Menschen arbeiten)</i></p></div><div class="brett leer">')
# Startseite: Überschriften führen zur Unterseite, dazu am Ende des Abschnitts ein Knopf «… im Detail»
e(f'<h3 class="ab">coachery{P} Alltagszeug</h3>', '<h3 class="ab">Alltagszeug.</h3>' + BYLINE)
drin('workshops', hole('workshops', r'<p class="wahl"><a class="btn"[^>]*>Workshop anfragen</a></p>'), '')
h = hole('fach', r'<a class="btn"[^>]*>Fachbegleitung anfragen</a>')
drin('fach', h, '')
DAZU = {'coaches': '<a class="btn hohl" href="#zeugs">Zeugs für Coaches</a>', 'workshops': f'<a class="btn hohl" href="mailto:{MAIL}?subject=Workshop">Workshop anfragen</a>', 'fach': h.replace('class="btn"', 'class="btn hohl"')}
for sid, ziel_, was in (('workshops', 'workshops', 'Workshops'), ('fach', 'supervision', 'Supervision'), ('unterwegs', 'unterwegs', 'Unterwägs'), ('coaches', 'coaches', 'Für Coaches'),
                        ('gast', 'zu-gast', 'Zu Gast'), ('lesestoff', 'essays', 'Essays'), ('laedeli', 'laden', 'Lädely')):
    ganzunten(sid, ziel_, was + ' im Detail', DAZU.get(sid, ''))
for sid, ziel_ in (('workshops', 'workshops'), ('supervision', 'supervision'), ('unterwegs', 'unterwegs'), ('coaches', 'coaches'), ('gast', 'zu-gast'), ('lesestoff', 'essays'), ('laedeli', 'laden'), ('ich', 'ueber-mich')):
    h = hole(sid, r'<h2[^>]*>.*?</h2>')
    a, b = h.index('>') + 1, h.rindex('</h2>')
    drin(sid, h, f'{h[:a]}<a class="titellink" href="#{ziel_}">{h[a:b]}</a></h2>')

# ---------- Über mich, Kontakt ----------
e('<footer class="band blau kontakt" id="kontakt">', '<footer class="band blau kontakt" id="lernen">')
i = t.index('<div class="slot"><b>(Kontakt und Anfrage)')
j = t.index('</div>', i) + 6
t = t[:i] + '<p class="wahl"><a class="btn" href="#nachricht">Nachricht schreiben</a><a class="btn hohl" href="#erstgespraech">Kostenloses Erstgespräch</a></p>' + t[j:]
e('<a class="btn hohl" href="#kontakt">Kostenloses Erstgespräch</a>', '<a class="btn hohl" href="#erstgespraech">Kostenloses Erstgespräch</a>')
ichtext = re.search(r'<div class="ichtext">(.*?)</div>', hole('ich', r'<div class="ichtext">.*?</div>'), re.S)[1]
e('@@ICHTEXT@@', ichtext)
e('@@HERZ@@', hole('ich', r'<svg class="herz".*?</svg>'))
drin('ich', ichtext + '</div>', ichtext + '</div>' + nur('start', '<p class="wahl"><a class="btn" href="#ueber-mich">Über mich im Detail</a></p>'))
h = hole('ich', r'<h2')
drin('ich', h, '<p class="kfrage ichfrage">Wer fragt hier eigentlich?</p><h2')
i = t.index('<div class="in">', t.index('<footer class="band blau kontakt"')) + len('<div class="in">')
j = t.index('<div class="fuss">', i)
a, b = t[i:j].split('</h3>', 1)
t = (t[:i] + '<div class="kontaktreihe"><div>' + a + '</h3><p class="kfrage">Was möchtest du mich fragen?</p>' + b
     + '</div><svg class="kontaktstuhl" data-bild="st-kontakt" viewBox="100 0 440 430" role="img" aria-label="Ein freier korallenroter Stuhl, daneben eine Tasse Kaffee. Auf der Sitzfläche steht kaum lesbar: nimm Platz"></svg></div>' + t[j:])

# ---------- Links, Menü, Fusszeile ----------
n = {'#ich': '#ueber-mich', '#gast': '#zu-gast', '#lesestoff': '#essays', '#laedeli': '#laden'}
for a, b in n.items():
    t = t.replace(f'href="{a}"', f'href="{b}"')
e('<a href="#coaches">Für Coaches</a><a href="#laden">Lädely<span class="punkt">.</span></a><a href="#kontakt">Kontakt</a>',
  '<a href="#coaches">Für Coaches</a><a href="#zu-gast">Zu Gast</a><a href="#essays">Essays</a><a href="#laden">Lädely<span class="punkt">.</span></a><a href="#ueber-mich">Über mich</a><a href="#kontakt">Kontakt</a>')
e('<a href="#start">Nach oben</a>', '<a href="#start" data-oben>Nach oben</a>')
i = t.index('<nav id="nav">')
j = t.index('</nav>', i)
t = t[:i] + re.sub(r'<a href="#([\w-]+)"', r'<a data-n="\1" href="#\1"', t[i:j]) + t[j:]

# ---------- Verhalten ----------
i = t.index('const aktiv=()=>')
j = t.index('\n// jeder Menüpunkt', i)
t = t[:i] + r'''const seiteJetzt=()=>document.body.dataset.seite||'start';
const aktiv=()=>{const zu={fach:'supervision',gast:'zu-gast',lesestoff:'essays',laedeli:'laden',ich:'ueber-mich'},h=innerHeight*.45,q=$$('main>section[id],footer[id]').filter(x=>x.offsetHeight&&x.getBoundingClientRect().top<h).pop(),s=seiteJetzt(),id=q&&q.id==='lernen'&&scrollY>40?'kontakt':s!=='start'?s:scrollY>40&&q&&(zu[q.id]||q.id);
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
 // derselbe Stuhl von der Seite, schaut nach rechts (r=1) oder links (r=-1)
 kseite=(x,y,s,r=1)=>{const st=(d,w)=>`<g fill="none" stroke-linecap="round" stroke-linejoin="round"><path d="${d}" stroke="#ff8f66" stroke-width="${w}"/><path d="${d}" transform="translate(${w*.23} ${w*.1})" stroke="#b9512b" stroke-width="${w*.26}" opacity=".6"/><path d="${d}" transform="translate(${-w*.22} ${-w*.13})" stroke="#ffd2bf" stroke-width="${w*.16}"/></g>`;
  return`<g transform="translate(${x} ${y}) scale(${s*r} ${s}) translate(-92 -298)">`+st('M60 180C60 220 66 258 74 290',12)+st('M128 180C126 220 122 258 118 290',12)+st('M52 232H136',9)+st('M50 158C52 118 46 84 34 54',10)+st('M44 166C50 112 42 56 20 12',14)
  +`<path d="M26 164V173Q28 184 92 184T158 173V164Z" fill="#b9512b"/><ellipse cx="92" cy="164" rx="66" ry="12.500" fill="#ff8f66"/><ellipse cx="92" cy="163.600" rx="65" ry="11.600" fill="none" stroke="#ffd2bf" stroke-width="1.700"/><ellipse cx="92" cy="164" rx="51" ry="8" fill="#ee7850" stroke="#ffd2bf" stroke-width="1.500"/>`
  +st('M42 182C38 222 26 262 14 297',14)+st('M144 182C148 222 156 262 166 297',14)+`<path d="M17 288L14 297M163 288L166 297" fill="none" stroke="#b9512b" stroke-width="14" stroke-linecap="round"/></g>`},
 // Teetasse mit Untertasse und Teebeutel, steht auf y
 kteetasse=(x,y,s,f='#fffaf4',b='#fffaf4')=>`<g transform="translate(${x} ${y}) scale(${s})"><ellipse cy="-4" rx="50" ry="9" fill="${b}"/><ellipse cy="-6" rx="34" ry="5" fill="#04252b" opacity=".14"/><path d="M33-44C60-48 60-18 26-18" fill="none" stroke="${f}" stroke-width="8" stroke-linecap="round"/><path d="M-38-52H38C38-22 24-7 10-7H-10C-24-7-38-22-38-52Z" fill="${f}"/><path d="M38-52C38-22 24-7 10-7H2C18-18 24-34 24-52Z" fill="#04252b" opacity=".13"/><ellipse cy="-52" rx="38" ry="9" fill="${f}"/><ellipse cy="-51.500" rx="32" ry="6.800" fill="#d98a3d"/><path d="M-18-50C-26-42-24-36-25-30" fill="none" stroke="#04252b" stroke-width="1.800"/><rect x="-33" y="-31" width="16" height="17" rx="2" fill="#ff8f66" stroke="#04252b" stroke-width="1.500"/></g>`,
 kdampf=(x,y,s,f='#fffaf4')=>`<g transform="translate(${x} ${y}) scale(${s})"><path class="dampf" d="M-11 0C-20-13 0-21-9-36" fill="none" stroke="${f}" stroke-width="4.500" stroke-linecap="round" opacity=".6"/><path class="dampf" d="M11-2C2-15 20-23 11-38" fill="none" stroke="${f}" stroke-width="4.500" stroke-linecap="round" opacity=".6"/></g>`,
 // Tasse Kaffee, steht auf y
 ktasse=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M34-46C62-50 62-14 30-16" fill="none" stroke="#fffaf4" stroke-width="9" stroke-linecap="round"/><path d="M-38-62H38L32-10Q30 0 20 0H-20Q-30 0-32-10Z" fill="#fffaf4"/><ellipse cy="-62" rx="38" ry="9" fill="#fffaf4"/><ellipse cy="-61" rx="32" ry="6.500" fill="#5b3a2b"/><path d="M38-62L32-10Q30 0 20 0H8Q20-30 20-54Z" fill="#083f49" opacity=".1"/><g transform="translate(-5 -28)">${CC(.05).replace('#fffaf4','#083f49')}</g><path d="M-12-84C-20-96-2-104-10-118M10-84C2-96 20-104 12-118" fill="none" stroke="#fffaf4" stroke-width="4" stroke-linecap="round" opacity=".55"/></g>`,
 // alles, was in einem Seilkreis steht
 imseil=(cx,cy,rx,ry,w,inhalt)=>{const id='se'+gfNr++,r=seilfein(Array.from({length:121},(_,i)=>{const t=-2.2+i/120*Math.PI*2;return[cx+Math.cos(t)*rx,cy+Math.sin(t)*ry]}),w);return r+inhalt+`<clipPath id="${id}"><rect x="${cx-rx-40}" y="${cy}" width="${rx*2+80}" height="${ry+40}"/></clipPath><g clip-path="url(#${id})">${r}</g>`},
 kschatten=(x,y,s=1,f='#083f49')=>`<ellipse cx="${x}" cy="${y-4*s}" rx="${104*s}" ry="${15*s}" fill="${f}" opacity=".09"/>`,
 // Rollschuh, schlicht: die Öffnung liegt hinter dem Stuhlbein, der Schuh davor; k = wohin sich das Bein oben neigt
 schuhoben=(x,y,s,k)=>`<ellipse cx="${x+k*s}" cy="${y-45*s}" rx="${18*s}" ry="${5.5*s}" fill="#04252b"/>`,
 schuhvorn=(x,y,s,k)=>`<g transform="translate(${x} ${y}) scale(${s})" stroke-linecap="round" stroke-linejoin="round"><path d="M${k-18}-45C${k-18}-28-21-20-21 10H44C44-4 33-12 20-15 15-25 ${k+18}-34 ${k+18}-45Q${k}-37 ${k-18}-45Z" fill="#083f49"/><path d="M11-13L24-16M6-23L19-26" stroke="#fffaf4" stroke-width="3"/><rect x="-23" y="9" width="69" height="8" rx="4" fill="#fffaf4"/><circle cx="-7" cy="28" r="11" fill="#ff8f66" stroke="#083f49" stroke-width="3.500"/><circle cx="31" cy="28" r="11" fill="#ff8f66" stroke="#083f49" stroke-width="3.500"/></g>`,
 rollstuhlfrei=(x,y,s)=>{const H=[[56.8,284,.84,6],[143.2,284,.84,-6]],V=[[21.6,298,1,11],[178.4,298,1,-11]];return`<g transform="translate(${x} ${y}) scale(${s}) translate(-100 -298)">${[...H,...V].map(q=>schuhoben(...q)).join('')}${korall(stuhlfein())}${[...H,...V].map(q=>schuhvorn(...q)).join('')}</g>`},
 // Wegweiser: Pfosten mit Hanfseil; der kleine steht in der Ferne
 wegpfosten=(x,o,u,b)=>`<path d="M${x-b/2} ${u}V${o+b*.4}Q${x-b/2} ${o} ${x} ${o}T${x+b/2} ${o+b*.4}V${u}Z" fill="#e5734a"/><path d="M${x+b*.16} ${u}V${o+b*.1}Q${x+b/2} ${o+b*.1} ${x+b/2} ${o+b*.5}V${u}Z" fill="#b9512b" opacity=".55"/><path d="M${x-b*.24} ${o+b}V${u-b}" stroke="#ffd2bf" stroke-width="${b*.08}" stroke-linecap="round"/>`,
 wickel=(x,y,b,n)=>Array.from({length:n},(_,i)=>{const Y=y+i*b*.36,d=`M${x-b*.56} ${Y+b*.12}L${x+b*.56} ${Y-b*.06}`;return`<path d="${d}" stroke="#b3a486" stroke-width="${b*.42}" stroke-linecap="round"/><path d="${d}" stroke="#fbf4e4" stroke-width="${b*.31}" stroke-linecap="round"/><path d="${[-.34,-.12,.1,.32].map(u=>`M${x+b*u} ${Y+b*(.14-.08*u)}L${x+b*(u+.1)} ${Y-b*.1}`).join('')}" stroke="#cdbd9c" stroke-width="${b*.05}"/>`}).join(''),
 wegklein=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})">${wegpfosten(0,-300,0,22)}${[[-262,-1,-4],[-204,1,3],[-146,-1,-2]].map(([Y,r,a])=>`<g transform="translate(0 ${Y}) rotate(${a}) scale(${r} 1)"><path d="M-46 -2H84L108 23 84 48H-46Z" transform="translate(0 4)" fill="#b9512b"/><path d="M-46 -2H84L108 23 84 48H-46Z" fill="#ff8f66"/></g>`).join('')}${wickel(0,-82,22,4)}</g>`;
// Figur im Seilkreis, v = 0 eng bis 1 weit
const raumfigur=(v,m)=>{const a=118+v*256,h=28+v*70,P=Math.PI,ring=(x,z)=>{const p=[];for(let i=0;i<=40;i++){const t=x+(z-x)*i/40;p.push([400+Math.cos(t)*a,474+Math.sin(t)*h])}return W.seil(p,15,1,1)};return ring(P*.98,P*2.02)+B(200,0,1,W.mensch('nein','ruhe',{m}))+ring(-.06,P+.06)};
// kleine Topfpflanze, steht auf y
const kpflanze=(x,y,s)=>`<g transform="translate(${x} ${y}) scale(${s})"><path d="M0-56C-4-92 -4-112 2-146M0-60C-16-84-28-94-44-102M0-60C14-82 28-90 46-94" fill="none" stroke="#083f49" stroke-width="4.500" stroke-linecap="round"/><path d="M2-184C24-166 24-138 4-118-16-136-18-164 2-184Z" fill="#083f49"/><path d="M-58-136C-34-132-22-112-28-88-52-88-68-110-58-136Z" fill="#7cc8c3"/><path d="M62-128C38-126 24-106 28-82 52-80 70-102 62-128Z" fill="#0f505c"/><path d="M2-176V-126M-52-128L-32-94M56-120L32-88" stroke="#fffaf4" stroke-width="2" stroke-linecap="round" opacity=".5"/><path d="M-36-56H36L28-6Q27 0 20 0H-20Q-27 0-28-6Z" fill="#ff8f66"/><rect x="-41" y="-66" width="82" height="16" rx="5" fill="#ff8f66"/><path d="M-36-50H36L35-43H-35Z" fill="#b9512b" opacity=".55"/><path d="M14-50H36L28-6Q27 0 20 0H8Q16-24 14-50Z" fill="#b9512b" opacity=".3"/></g>`;
const mini=(l,um=.0)=>l.map(q=>kschatten(q[0],q[1],q[2])).join('')+l.map(q=>kstuhl(...q)).join('');
Object.assign(BILD,{
 'k-workshops':()=>kschatten(284,140,.38)+kstuhl(284,138,.38)+imseil(116,134,108,23,5,kschatten(76,146,.38)+kschatten(156,146,.38)+kstuhl(76,144,.38)+kkopf(156,144,.38)),
 'k-supervision':()=>mini([[160,102,.28],[106,110,.31],[214,110,.31],[40,150,.41],[280,150,.41]]),
 'k-unterwegs':()=>rollstuhlfrei(160,142,.5),
 'rw-tasse':()=>ktasse(0,0,1).replace(/stroke="#fffaf4" stroke-width="4"/,'stroke="#083f49" stroke-width="4"'),
 'st-workshops':()=>kschatten(880,400,1.05)+kstuhl(880,398,1.08)+imseil(366,408,346,66,14,kschatten(236,426,1.08)+kschatten(490,426,1.08)+kstuhl(236,424,1.08)+kkopf(490,424,1.08)),
 'st-supervision':()=>mini([[500,262,.64],[326,296,.78],[674,296,.78],[130,406,1.04],[870,406,1.04]]),
 'st-unterwegs':()=>kschatten(262,420,1.16)+`<ellipse cx="530" cy="421" rx="44" ry="6" fill="#083f49" opacity=".09"/>${wegklein(530,420,.62)}<g id="rolli">${rollstuhlfrei(262,376,1.08)}</g>`,
 'wg-pfosten':()=>`<ellipse cx="210" cy="536" rx="196" ry="22" fill="#dff3f0"/>${wegpfosten(210,8,536,34)}<path d="M203 470C206 440 200 430 204 404M214 500C212 480 217 462 214 440" stroke="#b9512b" stroke-width="2.500" stroke-linecap="round" fill="none" opacity=".7"/>${wickel(210,352,34,5)}${seilfein([[226,398],[236,412],[233,432],[240,452],[237,470]],10)}<g fill="none" stroke="#083f49" stroke-width="5" stroke-linecap="round"><path d="M170 537C168 520 160 512 154 506M176 537C177 518 174 508 176 498M184 537C186 526 190 520 196 514M246 537C246 522 252 512 258 506M254 537C258 526 264 522 272 520"/></g><g fill="#7cc8c3"><ellipse cx="116" cy="536" rx="20" ry="11"/><ellipse cx="312" cy="538" rx="26" ry="13"/><ellipse cx="340" cy="541" rx="13" ry="7"/></g>`,
 'f-beisich':()=>raumfigur(.62,'ruhig'),
 'st-essays':()=>kschatten(280,404,1.25)+kstuhl(280,404,1.3)+`<path d="M186 234L204 200Q244 190 280 204Q316 190 356 200L374 234Q322 224 280 238Q238 224 186 234Z" fill="#083f49" stroke="#083f49" stroke-width="7" stroke-linejoin="round"/><path d="M194 226L210 196Q246 184 280 200V230Q240 214 194 226Z" fill="#fffaf4"/><path d="M366 226L350 196Q314 184 280 200V230Q320 214 366 226Z" fill="#fff1e6"/><path d="M280 200V230" stroke="#083f49" stroke-width="2" opacity=".4"/><path d="M217 201Q244 193 268 203M212 210Q242 202 268 212M207 219Q240 210 268 220M343 201Q316 193 292 203M348 210Q318 202 292 212" fill="none" stroke="#083f49" stroke-width="2.400" stroke-linecap="round" opacity=".5"/><path d="M292 232C296 250 288 262 294 282L301 275 309 280C304 262 308 248 304 230Z" fill="#7cc8c3"/>`,
 'st-laden':()=>kschatten(280,404,1.25)+kstuhl(280,404,1.3)+`<g transform="translate(${280-220*.56} ${240-374*.56}) scale(.56)">${BILD['a-shopper']().replace(/^<rect[^>]*>/,'')}</g>`,
 'st-kontakt':()=>kschatten(280,404,1.25,'#04252b')+kstuhl(280,404,1.3)+`<g transform="translate(280 240) scale(1 .46)"><text text-anchor="middle" font-size="27" letter-spacing=".3" fill="#8e3412" opacity=".6">nimm Platz</text></g>`+kteetasse(464,410,.92)+kdampf(464,350,.9),
 'st-zu-gast':()=>{const S='#dfe7e9',T='#7d9299';return kschatten(204,414,.95)+kstuhl(204,412,.9)
  // silbernes Mikrofon, baumelt von oben
  +`<g class="baumel"><path d="M204-400V22" stroke="#083f49" stroke-width="5"/><path class="rosette" d="M180 0H228Q226 11 204 11T180 0Z" fill="#ff8f66"/><rect x="196" y="16" width="16" height="16" rx="4" fill="${T}"/><path d="M176 74V50Q176 30 204 30T232 50V74" fill="none" stroke="${T}" stroke-width="6"/><rect x="180" y="38" width="48" height="84" rx="24" fill="${S}" stroke="${T}" stroke-width="3.500"/><path d="M188 52H220M184 62H224M184 92H224M186 102H222M192 112H216M194 42V68M204 40V68M214 42V68M194 88V118M204 88V120M214 88V118" stroke="${T}" stroke-width="2"/><rect x="178" y="70" width="52" height="17" rx="4" fill="#f6fafa" stroke="${T}" stroke-width="3"/><circle cx="204" cy="78.500" r="4" fill="#ff8f66"/><path d="M187 58Q188 48 195 44" fill="none" stroke="#fff" stroke-width="4" stroke-linecap="round"/></g>`
  // Plattenspieler auf dem Höckerchen
  +kschatten(420,414,.8)+`<g fill="none" stroke-linecap="round"><path d="M392 318L386 392M448 318L454 392" stroke="#b9512b" stroke-width="10"/><path d="M374 322L358 408M466 322L482 408" stroke="#ff8f66" stroke-width="13"/><path d="M370 370Q420 386 470 370" stroke="#ff8f66" stroke-width="8"/></g><path d="M344 312V320A76 15 0 0 0 496 320V312Z" fill="#b9512b"/><ellipse cx="420" cy="312" rx="76" ry="15" fill="#ff8f66"/><path d="M360 302H376V312H360ZM464 302H480V312H464Z" fill="#04252b"/><path d="M360 246H480L498 284H342Z" fill="#0f505c"/><rect x="342" y="283" width="156" height="21" rx="4" fill="#083f49"/><circle cx="480" cy="293.500" r="4.500" fill="#ff8f66"/><path d="M356 293.500H384" stroke="#7cc8c3" stroke-width="3" stroke-linecap="round"/><ellipse cx="409" cy="265" rx="53" ry="16" fill="#04252b"/><g fill="none" stroke="#5b9aa1" stroke-width="1.200" opacity=".85"><ellipse cx="409" cy="264.500" rx="45" ry="13.300"/><ellipse cx="409" cy="264.500" rx="37" ry="10.800"/><ellipse cx="409" cy="264.500" rx="29" ry="8.400"/></g><ellipse cx="409" cy="264.500" rx="17" ry="5" fill="#ff8f66"/><ellipse cx="409" cy="264.500" rx="3" ry="1.300" fill="#fffaf4"/><path d="M472 256L463 270 438 272" fill="none" stroke="${S}" stroke-width="4.500" stroke-linecap="round" stroke-linejoin="round"/><ellipse cx="472" cy="255" rx="7" ry="4.500" fill="${S}" stroke="${T}" stroke-width="2"/>`
  +kschatten(550,414,.34)+kpflanze(550,414,.72)},
 'c-zeichen':()=>CC(.62),
 'uk-ring':()=>seilfein(Array.from({length:161},(_,i)=>{const t=-2.2+i/160*Math.PI*2;return[380+Math.cos(t)*352,350+Math.sin(t)*318]}),19).replace(/^/,'<ellipse cx="380" cy="350" rx="352" ry="318" fill="#fffaf4"/>'),
 // Porträt im Siebdruck, gerahmt auf dem Stuhl, bis es ein Foto im Sitzen gibt
 'st-valentin':()=>kschatten(280,404,1.25)+kstuhl(280,404,1.3)+`<g transform="rotate(-2 280 150)"><rect x="190" y="38" width="180" height="200" rx="7" fill="#083f49"/><rect x="201" y="49" width="158" height="178" fill="#fbd5cb"/><svg x="201" y="49" width="158" height="178" viewBox="0 0 158 178"><image href="${document.documentElement.dataset.basis}bilder/valentin-badi.webp" x="-14" y="14" width="186" height="184"/></svg><path d="M201 49H359V227" fill="none" stroke="#04252b" stroke-width="2" opacity=".25"/></g>`,
 // Nimm Platz: zwei Stühle, Holztisch, Teekanne, zwei Tassen, eine umgedrehte Karte
 'st-tisch':()=>kschatten(140,430,1.05)+kschatten(620,430,1.05)+kschatten(380,432,.9)+kseite(140,428,1.16)+`<g id="kt-stuhl">${kseite(620,428,1.16,-1)}</g><path d="M380 262V412" stroke="#083f49" stroke-width="17"/><path d="M314 426Q380 388 446 426" fill="none" stroke="#083f49" stroke-width="14" stroke-linecap="round"/><path d="M248 252V262A132 21 0 0 0 512 262V252Z" fill="#b97a48"/><ellipse cx="380" cy="252" rx="132" ry="23" fill="#e3ae7c"/><path d="M276 250Q380 238 484 250M292 259Q380 268 470 259M330 243Q380 238 436 243" fill="none" stroke="#cf9560" stroke-width="2.500" stroke-linecap="round"/>`
  +`<g><path d="M352 206C324 208 322 176 306 168" fill="none" stroke="#083f49" stroke-width="13" stroke-linecap="round"/><path d="M420 180C456 176 456 220 416 220" fill="none" stroke="#083f49" stroke-width="10" stroke-linecap="round"/><path d="M342 196C342 168 358 158 384 158S426 168 426 196 412 244 384 244 342 224 342 196Z" fill="#083f49"/><path d="M352 190C352 176 360 169 370 167" fill="none" stroke="#5b9aa1" stroke-width="4" stroke-linecap="round"/><ellipse cx="384" cy="160" rx="27" ry="6.500" fill="#0f505c"/><circle cx="384" cy="149" r="7.500" fill="#ff8f66"/><g transform="translate(385 204)">${CC(.06)}</g></g>`
  +kteetasse(300,258,.62,'#0f505c','#fffaf4')+kdampf(300,214,.62,'#b9a68c')+kteetasse(466,258,.62,'#ff8f66','#fffaf4')+kdampf(466,214,.62,'#b9a68c')+kdampf(300,160,.5,'#b9a68c')
  +`<g id="kt-karte" role="button" tabindex="0" aria-label="Umgedrehte Karte auf dem Tisch. Antippen und umdrehen"><rect x="330" y="244" width="92" height="44" fill="transparent"/><g class="kt-hinten"><path class="kt-rand" d="M352 254H402L412 270H342Z" fill="#083f49" stroke="#fffaf4" stroke-width="2.500" stroke-linejoin="round"/><path d="M357 258H397L403 266H351Z" fill="none" stroke="#7cc8c3" stroke-width="1.500"/></g><g class="kt-vorn" style="display:none"><rect class="kt-rand" x="341" y="208" width="72" height="100" rx="7" fill="#ff8f66" stroke="#083f49" stroke-width="2.500"/><rect x="347" y="214" width="60" height="88" rx="4" fill="none" stroke="#083f49" stroke-width="1.200" opacity=".5"/><g font-size="13.500" text-anchor="middle" fill="#083f49" letter-spacing="-.4"><text x="377" y="246">Was führt</text><text x="377" y="262">dich</text><text x="377" y="278">hierher?</text></g></g></g>`,
 // Briefmarke mit Stuhl
 'ko-marke':()=>`<path d="M6 6H114V134H6Z" fill="#ffd2bf" stroke="#083f49" stroke-width="4" stroke-dasharray="1 9" stroke-linecap="round"/><rect x="14" y="14" width="92" height="112" fill="#b9e2de"/>${kstuhl(60,110,.3)}<g transform="translate(95 27)">${CC(.022).replace('#fffaf4','#083f49')}</g>`,
 // altes Telefon mit Drehscheibe auf dem Stuhl
 'ko-telefon':()=>kschatten(280,404,1.25)+kstuhl(280,404,1.3)+`<path d="M196 236C190 214 206 176 224 166H336C354 176 370 214 364 236Q362 244 352 244H208Q198 244 196 236Z" fill="#083f49"/><path d="M212 232C210 212 220 190 232 180" fill="none" stroke="#5b9aa1" stroke-width="4" stroke-linecap="round"/><path d="M236 168V150H254V162H306V150H324V168Z" fill="#04252b"/><g class="tf-hoerer" style="transform-box:fill-box;transform-origin:50% 60%"><path d="M182 158Q178 124 222 122H338Q382 124 378 158Q378 166 368 166H336Q327 166 326 156 325 147 314 147H246Q235 147 234 156 233 166 224 166H192Q182 166 182 158Z" fill="#083f49"/><path d="M198 138Q208 130 226 130H300" fill="none" stroke="#5b9aa1" stroke-width="4" stroke-linecap="round"/></g><circle cx="280" cy="203" r="35" fill="#fffaf4"/><g class="tf-scheibe" style="transform-box:fill-box;transform-origin:50% 50%"><circle cx="280" cy="203" r="31" fill="#7cc8c3"/>${Array.from({length:10},(_,i)=>{const a=-.9-i*.52;return`<circle cx="${(280+Math.cos(a)*22).toFixed(1)}" cy="${(203+Math.sin(a)*22).toFixed(1)}" r="4.900" fill="#083f49"/>`}).join('')}<circle cx="280" cy="203" r="11" fill="#ff8f66"/></g><path d="M364 232C392 240 404 262 392 288 384 306 400 318 396 344" fill="none" stroke="#083f49" stroke-width="5" stroke-linecap="round"/>`,
 pflanze:()=>kschatten(0,2,.45)+kpflanze(0,0,1),
 // Skalierungsseil: liegt in einer Linie am Boden
 skala:()=>seilfein(Array.from({length:120},(_,i)=>[-60+i*17.800,38+Math.sin(i*.31)*3.200]),13)+Array.from({length:11},(_,i)=>{const x=i*200,y=38+Math.sin((x+60)/17.8*.31)*3.2;return`<rect x="${x-6}" y="${(y-11).toFixed(1)}" width="12" height="22" rx="3" fill="#ff8f66"/><text x="${x}" y="98" font-size="42" text-anchor="middle" fill="#083f49" letter-spacing="-1.500">${i}</text>`}).join(''),
 // Karteikasten: Petrol, Messingschild mit C, korallenroter Griff
 'kx-kasten':()=>`<g class="kx-deckel"><path d="M14 30Q14 8 36 8H484Q506 8 506 30V62H14Z" fill="#0f505c"/><path d="M34 22H470" stroke="#5b9aa1" stroke-width="4" stroke-linecap="round" opacity=".7"/></g><path d="M8 54H512V224Q512 244 492 244H28Q8 244 8 224Z" fill="#083f49"/><path d="M8 54H512V66H8Z" fill="#04252b"/><rect x="24" y="80" width="472" height="148" rx="10" fill="none" stroke="#5b9aa1" stroke-width="2" opacity=".55"/><rect x="192" y="92" width="136" height="64" rx="7" fill="#c9a25a"/><rect x="200" y="100" width="120" height="48" rx="4" fill="#fffaf4"/><circle cx="197" cy="124" r="2.600" fill="#7a5c24"/><circle cx="323" cy="124" r="2.600" fill="#7a5c24"/><g transform="translate(260 124)">${CC(.068).replace('#fffaf4','#083f49')}</g><path d="M-2 120V172M522 120V172" stroke="#ff8f66" stroke-width="12" stroke-linecap="round"/>`,
 // ein leeres Regalbrett mit einem einzigen Heft
 'gm-heft':()=>`<path d="M90 238V282M530 238V282" stroke="#083f49" stroke-width="13"/><rect x="0" y="226" width="620" height="16" rx="5" fill="#083f49"/><g transform="translate(300 226) rotate(-7)"><rect x="-68" y="-182" width="136" height="182" rx="7" fill="#ff8f66"/><rect x="-68" y="-182" width="15" height="182" rx="5" fill="#b9512b"/><rect x="-32" y="-148" width="80" height="52" rx="5" fill="#fffaf4"/><path d="M-20-128H36M-20-113H14" stroke="#083f49" stroke-width="3.500" stroke-linecap="round" opacity=".45"/></g><path d="M372 224C392 224 400 224 420 224" stroke="#083f49" stroke-width="2" opacity="0"/>`,
 'st-coaches':()=>{const karte=(x,y,a,f)=>`<g transform="translate(${x} ${y}) rotate(${a})"><rect x="-21" y="-62" width="42" height="62" rx="6" fill="${f}" stroke="#083f49" stroke-width="2.500"/><text y="-28" font-size="27" fill="#083f49" text-anchor="middle">?</text></g>`;
  return kschatten(280,404,1.25)+kstuhl(280,404,1.3)
  // Hab & Gut, halb offen: Innenseite, Karten im Fach, Stift in der Lasche, Deckel nach links aufgeklappt
  +`<path d="M232 122H346Q356 122 356 132V230Q356 240 346 240H232Z" fill="#083f49"/><path d="M238 130H342Q348 130 348 136V226Q348 232 342 232H238Z" fill="#b9e2de"/>`
  +karte(264,186,-9,'#ff8f66')+karte(298,184,7,'#fffaf4')
  +`<path d="M238 176H322V232H238Z" fill="#7cc8c3"/><path d="M243 182H317" fill="none" stroke="#fffaf4" stroke-width="2" stroke-dasharray="6 4"/><g transform="translate(280 207)">${CC(.05).replace('#fffaf4','#083f49')}</g>`
  +`<rect x="330" y="140" width="10" height="76" rx="4" fill="#ff8f66" stroke="#083f49" stroke-width="2"/><path d="M330 216L335 228 340 216Z" fill="#083f49"/><rect x="325" y="172" width="20" height="12" rx="4" fill="#083f49"/>`
  +`<path d="M234 122L190 138Q184 140 184 147V246Q184 254 191 252L234 240Z" fill="#0f505c" stroke="#083f49" stroke-width="3" stroke-linejoin="round"/><path d="M227 133L194 145V243L227 233Z" fill="none" stroke="#7cc8c3" stroke-width="2" stroke-dasharray="6 4" opacity=".8"/>`
}});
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
 if(!ruhig&&'IntersectionObserver'in window){const io=new IntersectionObserver(l=>{if(l.some(x=>x.isIntersecting)){io.disconnect();schwing(4.5,3.6)}},{threshold:.6});io.observe(t)}});
''' + moebel.JS + regal.JS + ichkontakt.JS + r'''// Mein Raum: den Seilkreis enger und weiter ziehen, das Gesicht verändert sich mit
{const r=$('#raumregler'),s=$('#raumbild');if(r){const mal=()=>{const v=r.value/100;s.innerHTML=raumfigur(v,v<.16?'oh':v<.34?'zweifel':v<.52?'nachdenklich':v<.76?'ruhig':'freut')};r.oninput=mal;mal()}}
// Unterwägs: der Stuhl fährt auf Antippen eine Runde
{const b=$('.kopfbild[data-bild="st-unterwegs"]'),r=$('#rolli');if(b&&r&&!ruhig&&r.animate){let faehrt=0,da=0;
 const herein=()=>{if(da||!b.getBoundingClientRect().width)return;da=1;faehrt=1;r.animate([{transform:'translateX(-300px)',opacity:0},{opacity:1,offset:.16},{transform:'translateX(20px)',offset:.72,easing:'ease-in-out'},{transform:'translateX(-5px)',offset:.88,easing:'ease-in-out'},{transform:'none',opacity:1}],{duration:1900,easing:'cubic-bezier(.2,.6,.3,1)'}).onfinish=()=>faehrt=0};
 if('IntersectionObserver'in window){const io=new IntersectionObserver(l=>{if(l.some(x=>x.isIntersecting)){io.disconnect();herein()}},{threshold:.35});io.observe(b)}
 b.style.cursor='pointer';b.onclick=()=>{if(faehrt)return;faehrt=1;r.animate([{transform:'none'},{transform:'translateX(-26px)',offset:.12},{transform:'translateX(900px)',offset:.48},{transform:'translateX(900px)',opacity:0,offset:.49},{transform:'translateX(-900px)',opacity:0,offset:.5},{transform:'translateX(-900px)',opacity:1,offset:.51},{transform:'translateX(14px)',offset:.92},{transform:'none'}],{duration:2600,easing:'ease-in-out'}).onfinish=()=>faehrt=0}}}
// Zwei getrennte Anmeldungen. Entwurf: verschickt und speichert nichts.
$$('.zugangform').forEach(f=>f.onsubmit=e=>{e.preventDefault();const a=f.querySelector('.antwort2');a.textContent='Entwurf: Hier wird noch nichts verschickt oder gespeichert.';if(!f.classList.contains('frei')){a.textContent+=' Zum Ausprobieren sind die Regale jetzt offen.';dispatchEvent(new Event('zugangoffen'))}});
$$('[data-oben]').forEach(a=>a.onclick=e=>{e.preventDefault();e.stopPropagation();scrollTo({top:0,behavior:ruhig?'instant':'smooth'})});''' + t[j:]
k = t.rindex('}</script>')
t = t[:k] + r'''
{const h=$('.heimweg');if(h){const f=()=>h.classList.toggle('knapp',scrollY>140);addEventListener('scroll',f,{passive:true});f()}}
// «Zurück» landet auf der Startseite genau dort, wo man sie verlassen hat, auch mit ausgerollter Tafel
if(document.body.dataset.fest){const ab=(k,v)=>{try{return v===undefined?sessionStorage.getItem(k):v===null?sessionStorage.removeItem(k):sessionStorage.setItem(k,v)}catch(e){return null}};
 if(document.body.dataset.seite==='start'){const R=['rolle1','rolle2'].map(i=>document.getElementById(i)),art=(performance.getEntriesByType('navigation')[0]||{}).type;addEventListener('pagehide',()=>ab('cy-start',JSON.stringify({y:scrollY,r:R.map(x=>!x.hidden)})));
  if(!location.hash&&(ab('cy-zurueck')||art==='back_forward')){const a=JSON.parse(ab('cy-start')||'null');if(a){history.scrollRestoration='manual';R.forEach((x,i)=>{if(a.r[i]){x.hidden=false;document.querySelector(`[aria-controls=${x.id}]`).setAttribute('aria-expanded',true)}});const hin=()=>scrollTo({top:a.y,behavior:'instant'});requestAnimationFrame(hin);addEventListener('load',()=>setTimeout(hin,0))}}ab('cy-zurueck',null)}
 else $$('[data-zurueck]').forEach(a=>a.addEventListener('click',()=>ab('cy-zurueck','1')))}
// ---- Seiten ---- In der Vorschau wechselt die Adresse hinter dem #, die fertigen Seiten liegen als eigene Dateien daneben
const SEITEN=''' + repr({s['id']: re.sub(r'<.*?>', '', s['name']) for s in SEITEN}) + r''';
if(!document.body.dataset.fest){const TITEL=document.title;
 const zeigSeite=s=>{document.body.dataset.seite=s;document.body.classList.toggle('unterseite',s!=='start');$$('[data-auf]').forEach(x=>x.hidden=!x.dataset.auf.split(' ').includes(s));document.title=s==='start'?TITEL:SEITEN[s]+' – '+TITEL;aktiv()};
 let startY=0,geklickt=0,heimweg=0;document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;geklickt=1;heimweg=a.hasAttribute('data-zurueck');if(seiteJetzt()==='start')startY=scrollY},true);
 const geh=erst=>{const h=decodeURIComponent(location.hash.slice(1)),heim=!erst&&seiteJetzt()!=='start'&&(heimweg||!geklickt);geklickt=heimweg=0;if(h==='kiosk')return;if(SEITEN[h]){zeigSeite(h);return scrollTo({top:0,behavior:'instant'})}if(!h||h==='start'){zeigSeite('start');if(!erst)scrollTo({top:heim?startY:0,behavior:'instant'});return}
  const z=document.getElementById(h);if(!z)return zeigSeite('start');const a=z.closest('[data-auf]'),l=a&&a.dataset.auf.split(' ');let s=seiteJetzt();const nurSeite=z.closest('.nur-seite');if(l&&(!l.includes(s)||(nurSeite&&s==='start')))s=nurSeite||!l.includes('start')?l.find(x=>x!=='start'):'start';if(s!==seiteJetzt()||erst)zeigSeite(s);if(heim&&s==='start')return scrollTo({top:startY,behavior:'instant'});z.scrollIntoView({behavior:erst||ruhig?'instant':'smooth'})};
 addEventListener('hashchange',()=>geh());addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(a&&!a.hasAttribute('data-oben')&&a.getAttribute('href')===location.hash)geh()});document.body.dataset.seite='start';history.scrollRestoration='manual';geh(true);addEventListener('load',()=>setTimeout(()=>geh(true),0))}else{const hoch=document.documentElement.dataset.basis.replace('gemeinsam/','');$$('a[href^="#"]').forEach(a=>{const k=a.getAttribute('href').slice(1);if(SEITEN[k]&&!document.getElementById(k))a.setAttribute('href',hoch+k+'/')});aktiv()}
''' + t[k:]

CSS = '''
/* v30 – Seiten */
[data-auf][hidden]{display:none!important}body:not(.unterseite) .nur-seite.nur-seite.nur-seite.nur-seite,body.unterseite .nur-start.nur-start.nur-start.nur-start{display:none!important}
.unterseite .oben45{min-height:0;height:auto;overflow:visible;z-index:9}.einstieg h1{font-size:clamp(34px,4.5vw,67px)!important}.einstieg .fassung{padding-top:clamp(12px,1.2vw,20px)}@media(max-width:600px){.einstieg h1{font-size:min(7.5vw,46px)!important}}.fassung .lead+.lead{margin-top:12px}
.nurton{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}.einstiege{overflow:clip}.tafelwerk{width:min(100%,640px);margin:0 auto}.reihe{position:relative;transform-origin:50% 0;will-change:transform}.hangschild{transform-origin:50% 3%}.aufhaenger{display:block;width:100%;height:auto;margin-bottom:-4px;position:relative;z-index:2;pointer-events:none;overflow:visible}.hangschild h2{margin:0;max-width:none;font-size:inherit;letter-spacing:0;line-height:inherit}
.tafel{appearance:none;display:grid;grid-template-columns:minmax(0,1fr) auto;align-items:center;gap:6px 18px;width:100%;margin-top:-10px;padding:clamp(34px,5vw,48px) var(--einzug) clamp(28px,4.4vw,42px);border:0;border-radius:22px;background:#083f49;color:#fffaf4;text-align:left;cursor:pointer;-webkit-tap-highlight-color:transparent;font:inherit}.ttitel{font:800 clamp(31px,5.4vw,58px)/1 Bricolage,sans-serif;letter-spacing:-.042em;text-wrap:balance}.ttitel .punkt{display:inline-block}.thinweis{grid-column:1;font:500 clamp(16px,2vw,19px)/1.4 Figtree,sans-serif;letter-spacing:0;text-wrap:balance}.tafel .mpfeil{grid-column:2;grid-row:1/3}.tafel:focus-visible,.brettli:focus-visible{outline:3px solid #ff8f66;outline-offset:4px}
.mpfeil{display:block;flex:none;width:clamp(46px,6vw,62px);height:auto;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}[aria-expanded=true]>.mpfeil{transform:rotate(180deg)}
.rolle[hidden]{display:none}.rolle ul{list-style:none;margin:0;padding:0}.rolle .reihe{padding-top:19px}
.brettli{appearance:none;position:relative;display:flex;align-items:center;gap:clamp(16px,3.4vw,34px);width:100%;min-height:118px;padding:clamp(22px,3vw,28px) var(--einzug);border:0;border-radius:20px;background:var(--gischt);color:var(--blau);text-align:left;text-decoration:none;cursor:pointer;font:inherit;-webkit-tap-highlight-color:transparent}.haupt2{background:var(--apri)}.haupt3{background:var(--wasser)}
.schlaufe{position:absolute;left:5%;top:-35px;width:22px;height:50px;margin-left:-11px;z-index:2;overflow:visible;pointer-events:none}.schlaufe+.schlaufe{left:95%}.tafelwerk{--einzug:clamp(38px,6.6vw,56px)}
.bbild{display:block;flex:none;width:clamp(104px,26vw,190px);height:auto;overflow:visible}.btext{display:flex;flex-direction:column;gap:5px;text-wrap:balance}.brettli b{font:800 clamp(24px,4vw,34px)/1.04 Bricolage,sans-serif;letter-spacing:-.036em}.btext>span:not(.punkt),.btext small{font:500 clamp(16px,2vw,18px)/1.36 Figtree,sans-serif;letter-spacing:0}.btext small{font-style:italic}
.schlank{min-height:0;padding:20px var(--einzug) 19px;border-radius:16px}.schlank .btext{display:grid;grid-template-columns:minmax(0,.8fr) minmax(0,1fr);align-items:baseline;gap:4px 24px;width:100%}.brettli.schlank b{font-size:clamp(21px,3.2vw,28px)}#rolle2 li:nth-child(3n+2) .schlank{background:var(--apri)}#rolle2 li:nth-child(3n) .schlank{background:var(--puder)}@media(max-width:560px){.schlank{padding-block:17px 16px}.schlank .btext{grid-template-columns:minmax(0,1fr)}}
.undmehr{justify-content:space-between;min-height:104px;background:#fff;box-shadow:inset 0 0 0 3px var(--blau)}.undmehr>span{position:relative;isolation:isolate;font:800 clamp(34px,5.6vw,54px)/1.1 Bricolage,sans-serif;letter-spacing:-.038em}.undmehr .punkt{display:inline-block}.undmehr .stift{transition:fill .25s,fill-opacity .25s}
@media(hover:hover){.undmehr:hover .stift{fill:#7cc8c3;fill-opacity:1}.tafel:hover .mpfeil,.undmehr:hover .mpfeil{transform:translateY(5px)}[aria-expanded=true]:hover>.mpfeil{transform:rotate(180deg) translateY(5px)!important}a.brettli b{transition:color .2s}a.brettli:hover b{text-decoration:underline;text-decoration-color:#ff7d9b;text-decoration-thickness:4px;text-underline-offset:5px}}.undmehr:active .stift{fill:#7cc8c3;fill-opacity:1}
@media(prefers-reduced-motion:no-preference){[aria-expanded=false]>.mpfeil{animation:tippmich 2.8s ease-in-out infinite}@keyframes tippmich{0%,60%,100%{transform:none}72%{transform:translateY(7px)}84%{transform:translateY(-2px)}}}
@media(max-width:560px){a.brettli{padding-right:22px!important}}.bildkopf .in{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(18px,3vw,50px);align-items:center}.bildkopf svg:not(.stift){display:block;width:100%;height:auto;overflow:visible}.kfrage{margin:clamp(22px,2.6vw,40px) 0 0;font:800 clamp(25px,2.7vw,40px)/1.12 Bricolage,sans-serif;letter-spacing:-.034em;text-wrap:balance}.seitenkopf.bildkopf{padding-bottom:clamp(50px,6vw,90px)}
.wgross{margin:0;font:800 clamp(24px,2.3vw,35px)/1.16 Bricolage,sans-serif;letter-spacing:-.032em;text-wrap:pretty}.moebelraum{overflow:clip}.moebelraum .querlink{margin-top:26px}.pl-angaben{margin-top:clamp(56px,6vw,96px)}.pl-paar .mb-reihen{margin-top:0}.pl-paar .mb-reihen>div:first-child{border-top:0;padding-top:0}



.schraeg{display:inline-block;transform:skewX(-8deg)}.kdazu{margin:18px 0 0;font-size:clamp(17px,1.4vw,21px);line-height:1.45;max-width:30em}

.waldfrage{padding-top:clamp(40px,5vw,80px)}.waldfrage .kfrage{margin:0;max-width:17em}.ichfrage{margin:0 0 clamp(20px,2.4vw,36px)}
.kontaktreihe{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,.75fr);gap:clamp(20px,4vw,70px);align-items:end}.kontakt .kfrage{margin:22px 0 0}@media(min-width:801px){.kontaktreihe .mail{font-size:clamp(30px,4.3vw,70px)!important}}.kontaktstuhl{display:block;width:100%;height:auto;overflow:visible}@media(max-width:800px){.kontaktreihe{grid-template-columns:minmax(0,1fr)}.kontaktstuhl{width:min(74%,290px);margin:14px auto 0}}
.byline{margin:8px 0 0;font:700 clamp(20px,1.7vw,26px)/1.2 Bricolage,sans-serif;letter-spacing:-.025em}.seitenkopf .byline{margin-top:12px;font-size:clamp(24px,2.4vw,38px)}.abschluss{margin-top:clamp(34px,3.6vw,56px)}.wtext .punkte{grid-template-columns:minmax(0,1fr)}.wtext .whinweis{margin-top:26px}.kopfbild{max-height:520px}@media(min-width:801px){.seitenkopf.bildkopf h1{font-size:clamp(42px,5.2vw,86px)}}.in.abschluss{display:block!important}.unter .abschluss{padding-bottom:clamp(44px,5vw,80px)}.byline+.lead{margin-top:18px}
#tafel{row-gap:12px}#tafel .thinweis{grid-column:1/-1}#tafel .mpfeil{grid-row:1}.unterseite .gast .in.zwei{display:block}.unterseite .hoeren{width:min(100%,560px);margin-inline:auto}
.probierraum{text-align:center}.probierraum .lead{margin:16px auto 0}.probierraum svg#raumbild{display:block;width:min(100%,720px);height:auto;margin:clamp(6px,1vw,16px) auto 0;overflow:visible}.regler{display:flex;align-items:center;gap:16px;width:min(100%,520px);margin:18px auto 0;font-size:18px}.regler input{flex:1;appearance:none;-webkit-appearance:none;height:48px;margin:0;background:none;cursor:pointer}.regler input::-webkit-slider-runnable-track{height:12px;border-radius:9px;background:repeating-linear-gradient(115deg,#fbf4e4 0 7px,#d3c4a5 7px 9px);box-shadow:0 0 0 2px #c3b393}.regler input::-moz-range-track{height:12px;border-radius:9px;background:repeating-linear-gradient(115deg,#fbf4e4 0 7px,#d3c4a5 7px 9px);box-shadow:0 0 0 2px #c3b393}.regler input::-webkit-slider-thumb{-webkit-appearance:none;width:44px;height:44px;margin-top:-16px;border:4px solid var(--blau);border-radius:50%;background:#ff8f66}.regler input::-moz-range-thumb{width:36px;height:36px;border:4px solid var(--blau);border-radius:50%;background:#ff8f66}.regler input:focus-visible{outline:3px solid var(--blau);outline-offset:4px;border-radius:30px}
.weitere .chat{margin-top:0}
@supports((-webkit-background-clip:text) or (background-clip:text)){.uepunkte{background:linear-gradient(#ff8f66 0 31%,var(--blau) 31%);-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}}@media(forced-colors:active){.uepunkte{background:none;-webkit-text-fill-color:currentColor}}
.heimweg{position:sticky;z-index:8;bottom:calc(14px + env(safe-area-inset-bottom));display:flex;align-items:center;width:fit-content;height:52px;margin:-66px 0 14px max(14px,env(safe-area-inset-left));padding:0 15px;border-radius:99px;background:#fffaf4;box-shadow:0 0 0 3px #083f49;color:#083f49;font:700 18px/1 Figtree,sans-serif;text-decoration:none}.heimweg span{max-width:80px;padding-left:10px;overflow:hidden;white-space:nowrap;transition:max-width .3s,padding .3s,opacity .2s}.heimweg.knapp span{max-width:0;padding-left:0;opacity:0}@media(hover:hover){.heimweg.knapp:hover span{max-width:80px;padding-left:10px;opacity:1}}.heimweg svg{width:22px;fill:none;stroke:currentColor;stroke-width:3;stroke-linecap:round;stroke-linejoin:round}.heimweg:focus-visible{outline:3px solid #ff8f66;outline-offset:5px}@media(hover:hover){.heimweg:hover{background:#ff8f66}}@media print{.heimweg{display:none}}
.skala{width:100vw;margin:-14px 0 0 calc(50% - 50vw);overflow:clip}.bildkopf .skala svg:not(.stift){display:block;width:250vw;height:auto;margin-left:-112.5vw}.skala text{font-family:Bricolage,sans-serif;font-weight:800}@media(max-width:800px){.skala{margin-top:-26px}.bildkopf .skala svg:not(.stift){width:500vw;margin-left:-325vw}.kopfbild[data-bild="st-zu-gast"]{overflow:hidden!important}}@media(min-width:801px){.rosette{display:none}}.seitenkopf.bildkopf:has(.skala){padding-bottom:22px;overflow:clip}
.ortzeile{margin-top:16px}.darunter{margin:14px 0 0}.unter .gross{margin-top:22px;max-width:15em}.baumel{transform-box:view-box;transform-origin:204px -60px}@media(prefers-reduced-motion:no-preference){.baumel{animation:baumel 3.4s ease-in-out 4}@keyframes baumel{0%,100%{transform:none}25%{transform:rotate(3.4deg)}75%{transform:rotate(-2.6deg)}}}
h2+.byline,h1+.byline{position:relative;z-index:1;margin-top:clamp(19px,2.3vw,34px)!important}.gast .byline+.lead{margin-top:20px}.gast .nur-start p:not(.byline)+p{margin-top:10px}.seitenkopf h1{line-height:1.09!important}#kopf-supervision h1{line-height:1.17!important}
.in.abschluss{display:flex!important;flex-wrap:wrap;gap:12px 14px}.abschluss .btn{margin:0}#angebote{padding-bottom:clamp(20px,3vw,50px)}#workshops .abschluss{margin-top:clamp(40px,4vw,60px)}#fach .abschluss{margin-top:clamp(26px,3vw,44px)}#meldung:empty,#leiste:empty{display:none}
.waldfrage{padding-top:0!important}.unterseite .unter{padding-top:clamp(20px,2vw,34px)}
.unterseite .sup .in.zwei{display:block;text-align:center}.unterseite .sup .seilsatz{margin:0 auto}.unterseite .sup svg#traeger{display:block;width:min(100%,640px);height:auto;margin:clamp(18px,2vw,30px) auto 0}
.essayangaben{margin-bottom:34px}.essayangaben .mb-reihen{margin-top:22px}.essayangaben .mb-reihen>div{grid-template-columns:110px minmax(0,1fr)}
@media(min-width:561px) and (max-width:1000px){.dinge{display:grid!important;grid-template-columns:repeat(2,minmax(0,1fr))!important;max-width:none!important;width:auto!important}.dinge>*{grid-column:auto!important;width:auto!important;max-width:none!important}}
@media(max-width:1000px){.pl-paar.pl-angaben{grid-template-columns:minmax(0,1fr)}}@media(max-width:800px){.pl-paar.pl-paar{row-gap:46px}.at-wand h2+.kfrage{margin-top:30px}}
body{--wand:#fcecdc}.wand{background:var(--wand)}.skala{margin-bottom:clamp(0px,1vw,10px)}.at-raum{padding-top:clamp(40px,4.4vw,70px)!important}
.zeugstitel{margin-top:clamp(64px,7vw,110px);scroll-margin-top:100px}.zeugstitel p{margin:10px 0 0}.zeugstitel+.brett.leer{margin-top:clamp(30px,3.4vw,52px)}
#kt-karte{transform-box:fill-box;transform-origin:50% 50%}#kopf-kontakt{overflow:clip}#kopf-kontakt .at-licht.at-licht{width:min(520px,41%);right:5%;top:74px}@media(max-width:800px){#kopf-kontakt .at-licht.at-licht{width:96%;right:-12%;top:auto;bottom:34px}}
.titellink{color:inherit;text-decoration:none}.titellink:focus-visible{outline:3px solid var(--blau);outline-offset:6px;border-radius:8px}.titellink .stift{transition:fill .25s,fill-opacity .25s}@media(hover:hover){.titellink:hover .stift{fill:#7cc8c3;fill-opacity:1}}

@media(max-width:1100px){}@media(max-width:800px){.bildkopf .in{grid-template-columns:minmax(0,1fr)}.kfrage{margin-top:20px}.fassung .lead,.lead{font-size:17px}}@media(max-width:340px){.bbild{width:84px}.brettli{gap:12px}.tafelwerk{--einzug:32px!important}.brettli b{font-size:21px}}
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
t = t[:i] + CSS + moebel.CSS + regal.CSS + ichkontakt.CSS + t[i:]
for _a, _b in (('#d3b078', '#c3b393'), ('#d9bb88', '#d3c4a5'), ('#fbeccd', '#fbf4e4'), ('#c79f62', '#bfae8d'), ('#8a6431', '#b3a486'), ('#dcb878', '#fbf4e4'), ('#a87b3e', '#cdbd9c'), ('--seil:#fff1d2', '--seil:#fdf6e8')):
    t = t.replace(_a, _b)
open(O + 'badi-v50.html', 'w').write(re.sub(r'<!--/?(?:auf|nur)(?::[\w,-]+)?-->', '', t))

# ---------- Die echten Seiten ----------
Z = O + 'badi-v50/'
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
    h = h.replace('<a class="logo" href="#start"', f'<a class="logo" href="{heim}"').replace('href="#start" data-zurueck', f'href="{heim}" data-zurueck')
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
