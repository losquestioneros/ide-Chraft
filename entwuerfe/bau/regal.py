# Das Atelier für Coaches: Regale mit Kassetten und Heften, Karteikasten, Nachklang, leeres Regalbrett.
# Inhalte hier ändern. <i>(…)</i> = Vorschlag, noch zu prüfen.  'fehlt' = hier braucht es noch Text oder Ton.
# frei=True = ohne Registrierung offen.  mit = (Name, Tätigkeit, Link oder '', Bild 'valentin' oder '')
import json
from urllib.parse import quote
from angebote import MAIL

VALENTIN = ('Valentin Lerchi', 'Sozialarbeiter BSc, Fragender &amp; Perspektivenwechsler', '', 'valentin')
BREATH = [
    dict(id='box', frei=True, titel='Box Breathing.', farbe='#ff8f66', schrift='#083f49', dauer='4 Min. · Audio', mit=VALENTIN,
         text='<i>(Ein ruhiger Atem in vier gleichen Teilen. Ein paar Runden genügen.)</i>',
         anleitung=['Setz dich aufrecht hin, beide Füsse am Boden.', 'Atme 4 Sekunden ein.', 'Halte 4 Sekunden.', 'Atme 4 Sekunden aus.', 'Halte 4 Sekunden. Dann beginnst du wieder von vorn.'],
         takt=[['Einatmen', 4], ['Halten', 4], ['Ausatmen', 4], ['Halten', 4]], fehlt='Gesprochene Anleitung als Aufnahme'),
    dict(id='ccb', titel='Conscious Connected Breathing.', farbe='#fffaf4', schrift='#083f49', dauer='4 Min. · Audio', mit=None,
         text='<i>(Ein- und Ausatmen gehen ohne Pause ineinander über, sanft und ohne Druck. Wenn dir schwindlig wird, atme normal weiter. Bei Herz-Kreislauf-Erkrankungen, Epilepsie oder in der Schwangerschaft vorher ärztlich abklären.)</i>',
         anleitung=[], takt=[['Einatmen', 4], ['Ausatmen', 4]], fehlt='Fachlich geprüfte Anleitung, Hinweise zur Eignung und Rahmen der Begleitung'),
]
ACHTSAMKEIT = [
    dict(id='ankommen', titel='Ankommen.', farbe='#083f49', hoch=90, text='<i>(Spür beide Füsse am Boden und lass die Schultern sinken. Drei ruhige Atemzüge. Dann erst öffnest du die Tür.)</i>'),
    dict(id='sinne', titel='Die fünf Sinne.', farbe='#ff8f66', hoch=90, text='<i>(Nenne fünf Dinge, die du siehst, vier, die du spürst, drei, die du hörst, zwei, die du riechst, und eines, das du schmeckst.)</i>'),
    dict(id='gedanken', titel='Gedanken beobachten.', farbe='#f3bfb1', hoch=90, text='<i>(Lass Gedanken kommen und gehen wie Menschen, die draussen am Fenster vorbeilaufen. Du musst niemandem nachgehen.)</i>'),
    dict(id='freundlichkeit', titel='Freundlichkeit mit sich selbst.', farbe='#0f505c', hoch=100, text='<i>(Was würdest du einem Menschen, den du magst, jetzt sagen? Sag genau das zu dir.)</i>'),
    dict(id='innerteam', titel='Mein inneres Team.', farbe='#ffb296', hoch=90, text='<i>(Wer meldet sich in dir gerade zu Wort? Gib jeder Stimme einen Namen und hör ihr einen Satz lang zu.)</i>'),
]
# Register im Karteikasten. Zu jedem kommen einzelne Methoden, alle mit denselben sieben Fragen.
REGISTER = ['Erstgespräche', 'Auftrags&shy;klärung', 'Beziehungs&shy;gestaltung', 'Familiensetting', 'Kinder und Jugendliche', 'Paare', 'Teams und Gruppen', 'Widerstand und Ambivalenz',
            'Scham und Selbstwert', 'Grenzen und Abgrenzung', 'Ressourcen&shy;arbeit', 'Körper&shy;orientierte Methoden', 'Skalierungen', 'Perspektiven&shy;wechsel', 'Gesprächs&shy;abschlüsse', 'Transfer in den Alltag']
METHODE = [('Worum gehts?', '1 bis 2 Sätze', ''), ('Wann eignet sich die Methode?', '1 bis 2 Sätze', ''), ('Was brauche ich dafür?', 'Material, Raum, Zeit', ''), ('Wie gehe ich vor?', '3 bis 6 Schritte', ''),
           ('Worauf achte ich?', '1 bis 3 Punkte', ''), ('Welche Erfahrungen habe ich damit gemacht?', 'Persönlich, 3 bis 5 Sätze', 'Was hat funktioniert? Wo bin ich selbst an Grenzen gestossen? Was würde ich heute anders machen?'), ('Von wem stammt die Methode?', 'Name und Quelle', '')]
ERSTE = {'Erstgespräche': '<i>(Was soll nach diesem Gespräch anders sein? Auftrag klären, Rahmen vereinbaren und gemeinsam entscheiden, ob es passt.)</i>',
         'Familiensetting': '<i>(Wer spricht, wer schweigt, wer fehlt? Allen dieselbe Frage stellen und die Unterschiede stehen lassen.)</i>'}
NACHKLANG = ['Selbstreflexion nach einem Gespräch', 'Schwierige Begegnungen verarbeiten', 'Verantwortung zurückgeben', 'Eigene Grenzen wahrnehmen', 'Übertragung und Gegenübertragung reflektieren', 'Übergänge zwischen Gesprächen', 'Den Arbeitstag abschliessen']
# Übung, die zu einem Thema im Nachklang gehört
NACHKLANG_HEFT = {'Den Arbeitstag abschliessen':
    dict(id='bodyscan', titel='Bodyscan.', farbe='#7cc8c3', hoch=90, text='<i>(Geh mit der Aufmerksamkeit langsam von den Füssen bis zum Kopf. Nichts verändern, nur bemerken.)</i>')}
FRAGEN = ['Was klingt noch in mir nach?', 'Was gehört zu mir und was darf ich beim Gegenüber lassen?', 'Wo war ich ganz bei mir?', 'Was hat mich heute berührt?', 'Was möchte ich ins nächste Gespräch mitnehmen?']
offen = lambda x: f'<span class="tv"><small>{x}</small></span>'
RECORDER = '''<svg class="rw-rekorder" viewBox="0 0 360 262" aria-hidden="true"><path d="M70 62V34Q70 16 88 16H272Q290 16 290 34V62" fill="none" stroke="#083f49" stroke-width="13" stroke-linejoin="round"/><path d="M318 62L344 8" stroke="#5b9aa1" stroke-width="5" stroke-linecap="round"/><circle cx="345" cy="7" r="6" fill="#ff8f66"/>
<rect x="6" y="56" width="348" height="200" rx="26" fill="#083f49"/><rect x="18" y="68" width="324" height="176" rx="17" fill="none" stroke="#5b9aa1" stroke-width="2" opacity=".7"/>
<circle cx="93" cy="156" r="62" fill="#04252b"/><g class="rw-kegel"><circle cx="93" cy="156" r="48" fill="#7cc8c3"/><circle cx="93" cy="156" r="36" fill="none" stroke="#083f49" stroke-width="2" opacity=".45"/><circle cx="93" cy="156" r="17" fill="#ff8f66"/></g>
<rect x="170" y="88" width="160" height="104" rx="11" fill="#04252b"/><clipPath id="rwfenster"><rect x="170" y="88" width="160" height="104" rx="11"/></clipPath>
<g clip-path="url(#rwfenster)"><g class="rw-band"><rect x="176" y="94" width="148" height="92" rx="8" class="rw-huelle" fill="#ff8f66"/><rect x="186" y="102" width="128" height="58" rx="5" fill="#fffaf4"/><text class="rw-zeile1" x="250" y="117" font-size="12.500" text-anchor="middle" fill="#083f49"></text><text class="rw-zeile2" x="250" y="130" font-size="12.500" text-anchor="middle" fill="#083f49"></text>
<rect x="206" y="134" width="88" height="22" rx="11" fill="#083f49"/><g class="rw-spule"><circle cx="220" cy="145" r="8.500" fill="#fffaf4"/><path d="M220 138V152M213 145H227" stroke="#083f49" stroke-width="2.500"/></g><g class="rw-spule"><circle cx="280" cy="145" r="8.500" fill="#fffaf4"/><path d="M280 138V152M273 145H287" stroke="#083f49" stroke-width="2.500"/></g><path d="M206 186L212 168H288L294 186Z" fill="#083f49" opacity=".22"/></g></g>
<g class="rw-tasten"><rect x="172" y="204" width="46" height="22" rx="6" fill="#fffaf4"/><rect x="226" y="204" width="46" height="22" rx="6" fill="#b9e2de"/><rect x="280" y="204" width="46" height="22" rx="6" fill="#ff8f66"/><path d="M191 209.500V220.500L201 215Z" fill="#083f49"/><rect x="244" y="210" width="10" height="10" fill="#083f49"/></g></svg>'''
SCHLOSS = '<svg class="rw-schloss" viewBox="0 0 24 26" aria-hidden="true"><path d="M6.500 12V8A5.500 5.500 0 0 1 17.500 8V12" fill="none" stroke="currentColor" stroke-width="3"/><rect x="3" y="11" width="18" height="13" rx="3" fill="currentColor"/></svg>'
HERZ = '<svg class="at-herz" viewBox="0 0 24 22" aria-hidden="true"><path d="M12 20C5 15 2 11.500 2 7.500 2 4.500 4.300 2.300 7 2.300 9.200 2.300 11 3.500 12 5.500 13 3.500 14.800 2.300 17 2.300 19.700 2.300 22 4.500 22 7.500 22 11.500 19 15 12 20Z"/></svg>'
TASSE = '<svg class="rw-tasse" data-bild="rw-tasse" viewBox="-60 -130 130 136" aria-hidden="true"></svg>'


ZU = '<button type="button" class="rw-zurueck rw-x" aria-label="Schliessen"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6L18 18M18 6L6 18"/></svg></button>'


def person(mit, gross=False):
    """kleines Siebdruckporträt mit Name und Tätigkeit"""
    art = ' at-gross' if gross else ''
    if not mit:
        return f'<div class="at-person{art}"><span class="at-kopf" aria-hidden="true"></span><p>{offen("Porträt, Name, Tätigkeit, Link freiwillig")}</p></div>'
    name, tun, link, bild = mit
    kopf = '<span class="at-kopf"><img src="bilder/valentin-badi.webp" alt="" width="1584" height="1568" loading="lazy"></span>' if bild == 'valentin' else '<span class="at-kopf" aria-hidden="true"></span>'
    return f'<div class="at-person{art}">{kopf}<p>Mit <b>{f"<a href={chr(34)}{link}{chr(34)}>{name}</a>" if link else name}</b><span>{tun}</span></p></div>'


merken = lambda k: f'<button type="button" class="at-merken" data-merk="{k}" aria-pressed="false">{HERZ}<span>Merken</span></button>'


def ruecken(o, art):
    hoch = f'--h:{o["hoch"]}%;' if 'hoch' in o else ''
    zu = not o.get('frei')
    return (f'<li><button type="button" class="rw-{art}{" rw-gesperrt" if zu else ""}" data-rw="{o["id"]}" aria-expanded="false" aria-controls="rw-{o["id"]}" style="{hoch}--f:{o["farbe"]};--s:{o.get("schrift", "#083f49")}"><span>{o["titel"]}</span>'
            + (SCHLOSS + '<em>nach Registrierung</em>' if zu else '') + '</button></li>')


def schranke(k=''):
    return (f'<div class="rw-blatt rw-schranke{k}" hidden>{SCHLOSS}<h4></h4><p>Dieses Werkzeug kann nach einer Registrierung genutzt werden.</p><p class="wahl"><a class="btn" href="#zugang">Zugang anfragen</a></p>{ZU}</div>')


def heft(o):
    return (f'<article class="rw-blatt rw-buch" id="rw-{o["id"]}" hidden><div class="rw-seite rw-links">{person(o.get("mit"), True)}</div>'
            f'<div class="rw-seite rw-rechts"><h4>{o["titel"]}</h4><p>{o["text"]}</p>{offen("Anleitung in eigenen Worten, 5 bis 8 Sätze")}<p class="rw-knoepfe">{merken(o["id"])}</p></div>{ZU}</article>')


def regal(nr, thema, art, liste):
    """ein Regalboden mit Gegenständen, darunter das Feld, in dem die Übung aufgeht"""
    felder = ''
    for o in liste:
        if art == 'kassette':
            schritte = f'<ol><i>{"".join(f"<li>{x}</li>" for x in o["anleitung"])}</i></ol>' if o['anleitung'] else ''
            felder += (f'<div class="rw-blatt rw-ton" id="rw-{o["id"]}" hidden><h4>{o["titel"]}</h4><p class="rw-meta">{o["dauer"]}{"<span class=" + chr(34) + "stand da" + chr(34) + ">Frei zugänglich</span>" if o.get("frei") else ""}</p>{person(o["mit"])}'
                       f'<p class="rw-phase" aria-hidden="true"><b></b><span></span></p><p>{o["text"]}</p><p class="rw-knoepfe"><button type="button" class="btn rw-start">Abspielen</button>{merken(o["id"])}</p>'
                       f'<details class="rw-lesen"><summary>Anleitung lesen</summary>{schritte}{offen(o["fehlt"])}</details>{ZU}</div>')
        else:
            felder += heft(o)
    hinweis = '(Nimm eine Kassette heraus.)' if art == 'kassette' else '(Zieh ein Heft heraus.)'
    return (f'<div class="rw-platz" data-art="{art}"><div class="rw-regal"><h3><small>{nr}</small> {thema}</h3><div class="rw-fach"><ul>{"".join(ruecken(o, art) for o in liste)}</ul>{RECORDER if art == "kassette" else TASSE}</div></div>'
            f'<div class="rw-feld"><p class="rw-hinweis"><i>{hinweis}</i></p>{schranke()}{felder}</div></div>')


def karteikasten():
    karten = ''.join(f'<li><button type="button" class="kx-reiter" data-thema="{i}" aria-pressed="false">{x}</button></li>' for i, x in enumerate(REGISTER))
    fragen = ''.join(f'<div><dt>{a}</dt><dd>{"<i>(" + c + ")</i>" if c else ""}<span class="kx-erste"></span>{offen(b)}</dd></div>' for a, b, c in METHODE)
    return (f'<div class="kx" data-erste="{quote(json.dumps({REGISTER.index(k): v for k, v in ERSTE.items()}, ensure_ascii=False))}"><div class="kx-links"><div class="kx-raum"><ul class="kx-register" id="kx-register">{karten}</ul></div>'
            '<button type="button" class="kx-kasten" aria-expanded="true" aria-controls="kx-register"><svg data-bild="kx-kasten" viewBox="0 0 520 250" aria-hidden="true"></svg><span>Kasten öffnen</span></button></div>'
            '<div class="kx-feld"><p class="rw-hinweis"><i>(Öffne den Kasten und zieh ein Register heraus.)</i></p>'
            f'<article class="kx-karte" hidden><p class="kx-oben"><b></b><span>{offen("Name der Methode")}</span></p><div class="kx-sperre">{SCHLOSS}<p>Dieses Werkzeug kann nach einer Registrierung genutzt werden.</p><a class="btn" href="#zugang">Zugang anfragen</a></div><dl>{fragen}</dl>'
            f'<div class="kx-fuss">{person(None)}<span class="kx-merk">{merken("register")}</span></div></article></div></div>')


def nachklang():
    titel = felder = ''
    for x in NACHKLANG:
        o = NACHKLANG_HEFT.get(x)
        if o:
            titel += f'<li class="nk-mit"><div>{x}<button type="button" class="nk-heft rw-gesperrt" data-rw="{o["id"]}" aria-expanded="false" aria-controls="rw-{o["id"]}"><span>{o["titel"]}</span>{SCHLOSS}<em>nach Registrierung</em></button></div></li>'
            felder += heft(o)
        else:
            titel += f'<li><div>{x}</div></li>'
    return (f'<div class="nk" data-fragen="{quote(json.dumps(FRAGEN, ensure_ascii=False))}"><div class="nk-spieler"><button type="button" class="nk-platte" aria-label="Platte nochmals andrehen, nächste Frage"><svg data-bild="platte" viewBox="-250 -250 500 500" aria-hidden="true"></svg></button>'
            f'<p class="nk-frage" role="status">{FRAGEN[0]}</p><p class="nk-hinweis"><i>(Dreh die Platte nochmals an.)</i></p></div><div class="nk-liste rw-platz" data-art="heft"><ol>{titel}</ol><div class="rw-feld"><p class="rw-hinweis" hidden></p>{schranke()}{felder}</div><p class="nk-zu">{SCHLOSS}<span>Weitere können nach einer Registrierung genutzt werden.</span></p></div></div>')


def html(stift):
    return ('<section class="band at-wand rw-welt" id="instrument" data-auf="coaches"><svg class="at-licht" data-bild="regallicht" viewBox="0 0 900 700" aria-hidden="true"></svg><div class="in">'
            f'<h2>Sein Instrument <span class="m">{stift}stimmen</span>.</h2><p class="kfrage">Wie begegnest du dir selbst, bevor du anderen begegnest?</p><p class="lead">Best Practice zur Vorbereitung und bei sich ankommen.</p>'
            '<p class="at-dazu"><i>(Bevor wir anderen begegnen, begegnen wir uns selbst.)</i></p><p class="at-dazu"><i>(Eine Sammlung von Übungen, Ritualen und Erfahrungen von Coaches für Coaches. Zum Ankommen, Ausprobieren und Weitergeben.)</i></p>'
            f'<div class="rw-zwei">{regal("01", "Breath.", "kassette", BREATH)}{regal("02", "Achtsamkeit.", "heft", ACHTSAMKEIT)}</div></div></section>'
            f'<section class="band wasser rw-welt" id="praxis" data-auf="coaches"><div class="in"><h2>Aus der Praxis. Für die Praxis.</h2>{karteikasten()}</div></section>'
            f'<section class="band apri rw-welt" id="nachklang" data-auf="coaches"><div class="in"><h2>Nachklang.</h2>{nachklang()}</div></section>')


def gemeinschaft():
    return ('<section class="band at-wand rw-welt" id="mitmachen" data-auf="coaches"><div class="in"><h2>Von Coaches für Coaches.</h2>'
            f'<div class="gm"><div class="gm-brett" aria-hidden="true"><svg data-bild="gm-heft" viewBox="0 0 620 300"></svg></div><div><h3>Deins fehlt noch.</h3><p class="lead"><i>(Was hilft dir in deiner Arbeit? Welche Übung, welche Frage oder welches Ritual möchtest du mit anderen teilen?)</i></p>'
            f'<p class="wahl"><a class="btn" href="mailto:{MAIL}?subject={quote("Eigene Methode einreichen")}">Eigene Methode einreichen →</a></p></div></div></div></section>')


def wege():
    """kleiner Plan an der Atelierwand"""
    return '<ol class="at-wege">' + ''.join(f'<li><a href="#{k}">{x}</a></li>' for k, x in (('instrument', 'Sein Instrument stimmen.'), ('praxis', 'Aus der Praxis. Für die Praxis.'), ('nachklang', 'Nachklang.'))) + '</ol>'


CSS = '''
/* Regale für Coaches */
.rw-gesperrt .rw-schloss{position:absolute;left:50%;bottom:13px;width:19px;height:auto;margin-left:-9.5px}.rw-heft.rw-gesperrt .rw-schloss{bottom:10px;color:#fffaf4}.rw-kassette.rw-gesperrt .rw-schloss{bottom:4px;width:16px;margin-left:-8px;color:#fffaf4}.rw-gesperrt em{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}button:not(.rw-gesperrt)>.rw-schloss,button:not(.rw-gesperrt)>em{display:none}.rw-schranke{padding:26px clamp(20px,2.2vw,32px) 28px;border-radius:24px;background:#fffaf4}.rw-schranke>.rw-schloss{display:block;width:34px;height:auto;margin-bottom:16px;color:#ff8f66}.rw-ton .stand{margin-top:12px}
.rw-welt{overflow:clip}.rw-welt h2{max-width:14em}.rw-welt .lead{margin-top:22px}.rw-zwei{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3.4vw,56px);align-items:start;margin-top:clamp(34px,4vw,60px)}
.rw-regal{position:relative}.rw-regal h3{display:flex;align-items:baseline;gap:12px;margin:0 0 4px;font:800 clamp(28px,2.7vw,40px)/1 Bricolage,sans-serif;letter-spacing:-.04em}.rw-regal h3 small{font:700 17px/1 Figtree,sans-serif;letter-spacing:0;padding:5px 9px 6px;border-radius:99px;background:#ff8f66}.rw-regal:after{content:"";display:block;height:13px;margin:0 -10px;border-radius:4px;background:#083f49}.rw-regal:before{content:"";position:absolute;left:26px;right:26px;bottom:-20px;height:20px;background:linear-gradient(90deg,#083f49 0 12px,transparent 12px calc(100% - 12px),#083f49 calc(100% - 12px));opacity:.9}
.rw-fach{display:flex;align-items:flex-end;gap:clamp(10px,1.6vw,26px);height:clamp(298px,24vw,306px);padding:20px clamp(2px,.6vw,10px) 0}.rw-fach ul{display:flex;align-items:flex-end;gap:5px;height:100%;list-style:none;margin:0;padding:0}.rw-fach li{display:flex;align-items:flex-end;height:100%}
.rw-kassette,.rw-heft{appearance:none;position:relative;display:flex;align-items:center;justify-content:center;width:54px;height:var(--h,96%);margin:0;padding:0;border:0;border-radius:6px 6px 0 0;background:var(--f);color:var(--s);cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .28s cubic-bezier(.3,1.4,.5,1)}.rw-kassette span,.rw-heft span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 16px/1.1 Bricolage,sans-serif;letter-spacing:-.02em;white-space:nowrap}
.rw-kassette{box-shadow:inset 0 0 0 3px #083f49,inset 0 -26px 0 #083f49,inset 0 16px 0 #083f49}.rw-kassette span{padding-top:24px;padding-bottom:12px;font-size:14.5px}
.rw-heft{width:clamp(44px,3.7vw,54px);border-radius:5px 5px 1px 1px;align-items:flex-start;padding-top:9px}.rw-heft span{display:flex;align-items:center;justify-content:center;width:calc(100% - 12px);height:calc(100% - 42px);border-radius:4px;background:#fffaf4;color:#083f49;font-size:clamp(14px,1.1vw,15.5px)}.rw-heft:after{content:"";position:absolute;right:0;top:0;bottom:0;width:4px;background:#04252b;opacity:.16}
@media(hover:hover){.rw-kassette:hover,.rw-heft:hover{transform:translateY(-10px)}}.rw-kassette:focus-visible,.rw-heft:focus-visible{outline:3px solid #ff8f66;outline-offset:2px}.rw-fach [aria-expanded=true]{transform:translateY(-16px);opacity:.28}
.rw-rekorder{flex:1;min-width:0;width:100%;max-width:400px;max-height:94%;margin-left:auto;height:auto;overflow:visible}.rw-rekorder text{font-family:Bricolage,sans-serif;font-weight:700}.rw-band{opacity:0}.rw-spielt .rw-band,.rw-liegt .rw-band{opacity:1}.rw-kegel{transform-box:fill-box;transform-origin:50% 50%}.rw-spule{transform-box:fill-box;transform-origin:50% 50%}
@media(prefers-reduced-motion:no-preference){.rw-spielt .rw-spule{animation:rwdreh 3.4s linear infinite}@keyframes rwdreh{to{transform:rotate(-360deg)}}}
.rw-tasse{display:block;width:clamp(96px,10vw,140px);height:auto;margin:0 auto}
.rw-feld{margin-top:42px;scroll-margin:110px}.rw-hinweis{margin:0;font-size:clamp(18px,1.4vw,21px)}.rw-blatt[hidden]{display:none}.rw-blatt{position:relative}.rw-blatt h4{padding-right:44px}.rw-x{appearance:none;position:absolute;z-index:3;right:10px;top:10px;display:grid;place-items:center;width:46px;height:46px;margin:0;padding:0;border:0;border-radius:50%;background:none;cursor:pointer}.rw-x svg{width:24px;fill:none;stroke:#083f49;stroke-width:3;stroke-linecap:round}.rw-x:focus-visible{outline:3px solid #ff8f66}@media(hover:hover){.rw-x:hover{background:#ffd2bf}}.rw-blatt h4{margin:0;font:800 clamp(25px,2.3vw,34px)/1.06 Bricolage,sans-serif;letter-spacing:-.035em}.rw-blatt p{margin:12px 0 0}.rw-blatt .tv{display:block;margin-top:14px}
.rw-ton{padding:26px clamp(20px,2.2vw,32px) 28px;border-radius:24px;background:#fffaf4}.rw-phase{display:flex;align-items:center;gap:16px;min-height:52px}.rw-phase b{font:800 clamp(32px,3.2vw,46px)/1 Bricolage,sans-serif;letter-spacing:-.04em;color:#083f49;min-width:4.6em}.rw-phase span{display:flex;gap:7px}.rw-phase i{display:block;width:13px;height:13px;border-radius:50%;background:#083f49;opacity:.16}.rw-phase i.an{background:#ff8f66;opacity:1}.rw-ton .wahl{margin-top:22px}
.rw-buch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-radius:14px;box-shadow:0 0 0 7px #083f49;perspective:1400px;margin:7px}.rw-seite{padding:26px clamp(18px,1.9vw,28px) 28px;background:#fffaf4;min-height:270px}.rw-links{border-radius:9px 0 0 9px;border-right:2px solid #083f4926;transform-origin:100% 50%}.rw-rechts{border-radius:0 9px 9px 0;background:repeating-linear-gradient(#fffaf4 0 31px,#083f4914 31px 32.500px)}.rw-blatt .rw-thema{margin:0 0 10px;font-weight:600;font-size:16px}.rw-blatt .rw-wer{margin-top:26px;font-weight:700}.rw-rechts p{margin-top:0;line-height:32.500px}
@media(max-width:1000px){.rw-zwei{grid-template-columns:minmax(0,1fr)}.rw-zwei{gap:54px}}
@media(max-width:560px){.rw-kassette span{font-size:14px;padding-top:20px;padding-bottom:10px}.rw-fach{height:300px;padding-inline:8px;gap:8px}.rw-kassette{width:48px}.rw-heft{width:46px}.rw-buch{grid-template-columns:minmax(0,1fr)}.rw-seite{min-height:0}.rw-links{border-radius:9px 9px 0 0;border-right:0;border-bottom:2px solid #083f4926;transform-origin:50% 100%}.rw-rechts{border-radius:0 0 9px 9px}}
@media(max-width:340px){.rw-heft{width:42px}.rw-kassette{width:44px}.rw-fach ul{gap:3px}}
/* Atelier */
.at-wand{--licht:#fffaf4;position:relative;isolation:isolate;background:var(--wand);overflow:clip}.at-licht{position:absolute;z-index:-1;right:-4%;top:clamp(150px,15vw,230px);width:min(1000px,74%);overflow:visible;pointer-events:none}.at-wand .kfrage{max-width:20em}.bildkopf.wand{--licht:#fffaf4;position:relative;isolation:isolate}.bildkopf.wand .at-licht.at-licht{width:min(690px,52%);right:1%;top:clamp(92px,8.4vw,122px)}@media(max-width:800px){.bildkopf.wand .at-licht.at-licht{width:100%;right:-20%;top:auto;bottom:138px}}.at-dazu{margin:12px 0 0;max-width:38em;font-size:clamp(17px,1.35vw,20px);line-height:1.45}.at-dazu+.at-dazu{margin-top:4px}
.at-person{display:flex;align-items:center;gap:14px;margin-top:16px}.at-person p{margin:0!important;line-height:1.3!important}.at-person p>span:not(.tv){display:block;font-size:16px}.at-person .tv{margin:0!important}.at-kopf{position:relative;flex:none;display:block;width:64px;height:64px;border-radius:50%;overflow:hidden;background:radial-gradient(circle,#083f49 0 22%,transparent 24%) 0 0/7px 7px,#ffd2bf;box-shadow:0 0 0 2.5px #083f49}.at-kopf img{position:absolute;width:236%;max-width:none;height:auto;left:-68%;top:2%;background:#ffd2bf}.at-gross{flex-direction:column;align-items:flex-start;gap:20px;margin-top:0}.at-gross .at-kopf{width:clamp(104px,10vw,138px);height:clamp(104px,10vw,138px)}
.rw-meta{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px;font-weight:600}.rw-blatt .rw-meta .stand{margin:0}.rw-knoepfe{display:flex;flex-wrap:wrap;align-items:center;gap:10px 18px;margin-top:20px!important}.rw-knoepfe .btn{margin:0}.rw-start:before{content:"";display:inline-block;width:0;height:0;margin-right:11px;border:7px solid transparent;border-left:12px solid currentColor;border-right:0;vertical-align:-1px}.rw-start.spielt:before{width:12px;height:12px;border:0;background:currentColor}.at-merken{appearance:none;display:inline-flex;align-items:center;gap:9px;min-height:46px;margin:0;padding:0 6px;border:0;background:none;color:#083f49;font:700 17px/1 Figtree,sans-serif;cursor:pointer}.at-herz{width:25px;height:auto;fill:none;stroke:#083f49;stroke-width:2.4;stroke-linejoin:round}.at-merken[aria-pressed=true] .at-herz{fill:#ff8f66}.at-merken:focus-visible{outline:3px solid #ff8f66;outline-offset:2px;border-radius:8px}.rw-lesen{margin-top:20px!important;padding:0!important;border:0!important;border-top:2px solid #083f4922!important;border-radius:0!important;background:none!important;box-shadow:none!important}.rw-lesen summary{padding:16px 0 4px!important;font-size:18px!important;font-weight:700;cursor:pointer}.rw-lesen ol{margin:0 0 12px;padding-left:22px}.rw-lesen li{padding:3px 0}.rw-gemerkt:before{content:""!important;position:absolute!important;left:50%!important;right:auto!important;top:-9px!important;width:18px!important;height:18px!important;margin-left:-9px;border-radius:50%;background:#ff8f66!important;box-shadow:0 0 0 3px #fffaf4;opacity:1!important}.rw-rechts h4+p{margin-top:12px}
.at-wege{list-style:none;counter-reset:w;margin:34px 0 0;padding:0;display:grid;gap:10px;justify-items:start}.at-wege a{counter-increment:w;display:inline-flex;align-items:center;gap:14px;padding:10px 20px 11px 11px;border-radius:99px;background:#fffaf4;color:#083f49;font:800 clamp(18px,1.5vw,22px)/1.1 Bricolage,sans-serif;letter-spacing:-.025em;text-decoration:none}.at-wege a:before{content:counter(w);display:grid;place-items:center;flex:none;width:34px;height:34px;border-radius:50%;background:#ff8f66}.at-wege a:focus-visible{outline:3px solid #083f49;outline-offset:3px}@media(hover:hover){.at-wege a:hover{background:#ffd2bf}}
.at-raum{padding-bottom:0!important}.at-raum .in{position:relative;padding-bottom:clamp(40px,5vw,72px)}.at-raum:after{content:"";position:absolute;z-index:-1;left:0;right:0;bottom:0;height:clamp(78px,8.2vw,110px);background:#f3c9b3;border-top:7px solid #e9b39a}.at-pflanze{position:absolute;right:-2%;bottom:clamp(26px,3vw,46px);width:clamp(84px,9vw,128px);height:auto}@media(max-width:1380px){.at-pflanze{display:none}}
/* Karteikasten */
.kx{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(28px,4vw,64px);align-items:start;margin-top:clamp(30px,4vw,60px)}.kx-links{position:relative;max-width:560px;width:100%;margin-inline:auto}.kx-raum{position:relative;z-index:1;overflow:clip;padding:0 5.5%}.kx-register{list-style:none;margin:0;padding:10px 0 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:0 6px}.kx-register li{min-width:0}.kx-reiter{appearance:none;display:flex;align-items:center;width:100%;min-height:54px;margin:0;padding:8px 14px 9px;border:0;border-bottom:7px solid #083f4926;border-radius:11px 11px 0 0;background:var(--f);color:#083f49;font:700 clamp(16px,1.3vw,18px)/1.15 Bricolage,sans-serif;letter-spacing:-.02em;text-align:left;cursor:pointer;transition:transform .22s;-webkit-tap-highlight-color:transparent}.kx-register li:nth-child(4n+1){--f:#fffaf4}.kx-register li:nth-child(4n+2){--f:#fbe1d8}.kx-register li:nth-child(4n+3){--f:#ffd2bf}.kx-register li:nth-child(4n){--f:#e4f4f1}.kx-reiter[aria-pressed=true]{background:#ff8f66;transform:translateY(-7px)}.kx-reiter:focus-visible{outline:3px solid #083f49;outline-offset:-4px}@media(hover:hover){.kx-reiter:hover{transform:translateY(-7px)}}
.kx-kasten{appearance:none;position:relative;display:block;width:100%;margin:-4px 0 0;padding:0;border:0;background:none;color:#fffaf4;cursor:pointer;-webkit-tap-highlight-color:transparent}.kx-kasten svg{display:block;width:100%;height:auto;overflow:visible}.kx-kasten>span{position:absolute;left:50%;bottom:9%;transform:translateX(-50%);padding:9px 20px 10px;border-radius:99px;background:#ff8f66;color:#083f49;font:700 17px/1.1 Figtree,sans-serif;white-space:nowrap}.kx-kasten[aria-expanded=true]{margin-top:-10.5%}@media(max-width:340px){.kx-reiter{padding-inline:8px;font-size:15px}}.kx-deckel{transition:opacity .2s}.kx-kasten[aria-expanded=true] .kx-deckel{opacity:0}.kx-kasten:focus-visible{outline:3px solid #ff8f66;outline-offset:4px;border-radius:18px}
.kx-karte{padding:0 clamp(20px,2.4vw,38px) 30px;border-radius:12px;background:#fffaf4}.kx-karte[hidden]{display:none}.kx-oben{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 18px;margin:0 calc(-1*clamp(20px,2.4vw,38px));padding:20px clamp(20px,2.4vw,38px) 14px;border-bottom:4px solid #ff8f66}.kx-oben b{font:800 clamp(26px,2.4vw,36px)/1.05 Bricolage,sans-serif;letter-spacing:-.038em}.kx-oben .tv small{margin:0}.kx-karte dl{margin:0}.kx-karte dl>div{padding:13px 0;border-bottom:1.5px solid #083f4922}.kx-karte dt{font:700 18px/1.25 Bricolage,sans-serif;letter-spacing:-.02em}.kx-karte dd{margin:7px 0 0}.kx-karte dd i{display:block;margin-bottom:8px}.kx-karte dd .tv small{margin:0}.kx-sperre{margin-top:20px;padding:20px 22px 22px;border-radius:16px;background:#e4f4f1}.kx-sperre .rw-schloss{width:28px;height:auto;color:#ff8f66}.kx-sperre p{margin:8px 0 14px}.kx-sperre .btn{margin:0}.zugang-offen .kx-sperre{display:none}html:not(.zugang-offen) .kx-karte dd,html:not(.zugang-offen) .kx-fuss{display:none}.kx-fuss{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px 20px}
/* Nachklang */
.nk{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(30px,5vw,90px);align-items:center;margin-top:clamp(26px,3vw,46px)}.nk-spieler{display:flex;flex-direction:column;align-items:center;text-align:center}.nk-platte{appearance:none;width:min(78%,400px);aspect-ratio:1;margin:0;padding:0;border:0;border-radius:50%;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent}.nk-platte svg{display:block;width:100%;height:auto}.nk-platte:focus-visible{outline:3px solid #083f49;outline-offset:6px}.nk-frage{display:grid;place-items:center;min-height:2.5em;margin:24px 0 0;max-width:17em;font:800 clamp(25px,2.5vw,38px)/1.14 Bricolage,sans-serif;letter-spacing:-.034em;text-wrap:balance}.nk-hinweis{margin:10px 0 0}.nk-liste ol{list-style:none;counter-reset:n;margin:0;padding:0}.nk-liste li{counter-increment:n;display:flex;gap:16px;align-items:baseline;padding:15px 0;border-bottom:2px solid #083f4922;font:700 clamp(18px,1.5vw,22px)/1.25 Bricolage,sans-serif;letter-spacing:-.022em}.nk-liste li:before{content:"A" counter(n);flex:none;width:30px;font:700 16px/1 Figtree,sans-serif;color:#a5401a;letter-spacing:0}.nk-liste .rw-feld{margin-top:0}.nk-liste .rw-blatt{margin-top:20px}.nk-liste .rw-hinweis[hidden]{display:none}.nk-heft{appearance:none;display:flex;width:fit-content;align-items:center;gap:11px;min-height:46px;margin:10px 0 0;padding:0 17px 1px 9px;border:0;border-left:9px solid #0f505c;border-radius:5px 9px 9px 5px;background:#7cc8c3;color:#083f49;font:700 17px/1 Bricolage,sans-serif;letter-spacing:-.02em;cursor:pointer;-webkit-tap-highlight-color:transparent}.nk-heft.nk-heft .rw-schloss{position:static;width:15px;height:auto;margin:0}.nk-heft[aria-expanded=true]{background:#ff8f66;border-color:#b9512b}.nk-heft:focus-visible{outline:3px solid #083f49;outline-offset:3px}@media(hover:hover){.nk-heft:hover{transform:translateX(4px)}}
.nk-zu{display:flex;gap:12px;align-items:center;margin:18px 0 0}.nk-zu .rw-schloss{flex:none;width:19px;height:auto;color:#ff8f66}.zugang-offen .nk-zu{display:none}
/* leeres Regalbrett */
.gm{display:grid;grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);gap:clamp(28px,5vw,80px);align-items:center;margin-top:clamp(20px,3vw,40px)}.gm-brett svg{display:block;width:100%;height:auto;overflow:visible}.gm h3{margin:0;font:800 clamp(32px,3.4vw,52px)/1 Bricolage,sans-serif;letter-spacing:-.042em}.gm .lead{margin-top:16px}
@media(max-width:700px){.at-licht{width:128%;right:-34%;top:112px}}@media(max-width:900px){.kx,.nk,.gm{grid-template-columns:minmax(0,1fr)}}
'''

JS = r'''// Regale für Coaches: Kassetten legen sich in den Recorder, Hefte schlagen sich auf
$$('.rw-platz').forEach(w=>{const TAKT=''' + json.dumps({o['id']: o['takt'] for o in BREATH}) + r''',ist=w.dataset.art==='kassette',alle=q=>[...w.querySelectorAll(q)],knoepfe=alle('button[data-rw]'),hin=w.querySelector('.rw-hinweis'),feld=w.querySelector('.rw-feld'),rek=w.querySelector('.rw-rekorder'),schranke=w.querySelector('.rw-schranke'),zu=k=>k.classList.contains('rw-gesperrt'),blatt=k=>zu(k)?schranke:document.getElementById('rw-'+k.dataset.rw);
 let da=null,uhren=[],ctx=null,filter,laut;
 // Atemgeräusch: leises Rauschen, das beim Einatmen heller und beim Ausatmen dunkler wird, dazu ein sanfter Ton beim Wechsel
 const klang=()=>{const K=window.AudioContext||window.webkitAudioContext;if(!K)return;if(!ctx){ctx=new K;const n=ctx.sampleRate*3,b=ctx.createBuffer(1,n,ctx.sampleRate),d=b.getChannelData(0);let v=0;for(let i=0;i<n;i++){v=.96*v+.04*(Math.random()*2-1);d[i]=v*5}for(let i=0;i<4000;i++){const m=i/4000;d[i]=d[i]*m+d[n-4000+i]*(1-m)}
   const q=ctx.createBufferSource();q.buffer=b;q.loop=true;q.loopEnd=(n-4000)/ctx.sampleRate;filter=ctx.createBiquadFilter();filter.type='bandpass';filter.Q.value=.7;laut=ctx.createGain();laut.gain.value=0;q.connect(filter).connect(laut).connect(ctx.destination);q.start()}ctx.resume()};
 const atem=(was,s)=>{if(!ctx)return;const t=ctx.currentTime,g=laut.gain,f=filter.frequency,ein=was==='Einatmen',halt=was==='Halten';[g,f].forEach(x=>{const v=x.value;x.cancelScheduledValues(t);x.setValueAtTime(v,t)});
  if(halt)g.linearRampToValueAtTime(0,t+.35);else{f.linearRampToValueAtTime(ein?420:1000,t+.08);f.linearRampToValueAtTime(ein?1100:330,t+s);g.linearRampToValueAtTime(ein?.34:.3,t+s*(ein?.65:.25));g.linearRampToValueAtTime(.015,t+s)}
  const o=ctx.createOscillator(),p=ctx.createGain();o.frequency.value=ein?392:halt?330:262;p.gain.setValueAtTime(0,t);p.gain.linearRampToValueAtTime(.09,t+.03);p.gain.exponentialRampToValueAtTime(.0005,t+1.5);o.connect(p).connect(ctx.destination);o.start(t);o.stop(t+1.6)};
 const still=()=>{uhren.forEach(clearTimeout);uhren=[];if(rek)rek.classList.remove('rw-spielt');const k=rek&&rek.querySelector('.rw-kegel');if(k){k.style.transition='transform .6s';k.style.transform=''}if(ctx){laut.gain.cancelScheduledValues(ctx.currentTime);laut.gain.setValueAtTime(0,ctx.currentTime);ctx.suspend()}if(da&&ist&&!zu(da)){const b=blatt(da);{const t=b.querySelector('.rw-start');t.textContent='Abspielen';t.classList.remove('spielt')}b.querySelector('.rw-phase').style.display='none'}};
 const spiel=()=>{still();klang();const b=blatt(da),T=TAKT[da.dataset.rw],p=b.querySelector('.rw-phase'),wort=p.firstElementChild,punkte=p.lastElementChild,kegel=rek.querySelector('.rw-kegel'),ende=performance.now()+4*60000;let i=0;p.style.display='';{const t=b.querySelector('.rw-start');t.textContent='Stopp';t.classList.add('spielt')}rek.classList.add('rw-spielt');
  const schritt=()=>{if(!feld.offsetHeight||performance.now()>ende)return still();const[was,s]=T[i++%T.length];wort.textContent=was;punkte.innerHTML='<i></i>'.repeat(s);atem(was,s);for(let n=0;n<s;n++)uhren.push(setTimeout(()=>punkte.children[n]&&punkte.children[n].classList.add('an'),n*1000));
   if(!ruhig&&was!=='Halten'){kegel.style.transition=`transform ${s}s cubic-bezier(.4,0,.5,1)`;kegel.style.transform=was==='Einatmen'?'scale(1.24)':'scale(.9)'}uhren=uhren.slice(-12);uhren.push(setTimeout(schritt,s*1000))};schritt()};
 const weg=()=>{if(!da)return;still();blatt(da).hidden=true;da.setAttribute('aria-expanded',false);if(rek)rek.classList.remove('rw-liegt');hin.hidden=!hin.textContent;da=null};
 const nimm=k=>{const gleich=da===k;weg();if(gleich)return;da=k;k.setAttribute('aria-expanded',true);hin.hidden=true;const b=blatt(k);b.hidden=false;
  if(zu(k)){b.querySelector('h4').innerHTML=k.querySelector('span').innerHTML;if(!ruhig&&b.animate)b.animate([{transform:'translateY(-30px)',opacity:0},{transform:'none',opacity:1}],{duration:300,easing:'ease-out'})}
  else if(ist){const t=k.querySelector('span').textContent.replace('.','').split(' '),m=t.length>2?Math.ceil(t.length*.6):t.length;rek.querySelector('.rw-zeile1').textContent=t.slice(0,m).join(' ');rek.querySelector('.rw-zeile2').textContent=t.slice(m).join(' ');rek.querySelector('.rw-huelle').setAttribute('fill',k.style.getPropertyValue('--f')==='#fffaf4'?'#7cc8c3':k.style.getPropertyValue('--f'));rek.classList.add('rw-liegt');
   if(!ruhig&&rek.animate)rek.querySelector('.rw-band').animate([{transform:'translateY(-110px)'},{transform:'translateY(5px)',offset:.75},{transform:'none'}],{duration:620,easing:'cubic-bezier(.3,.7,.4,1)'});
   klang();b.querySelector('.rw-phase').style.display='none';uhren.push(setTimeout(spiel,ruhig?0:700))}
  else if(!ruhig&&b.animate){const schmal=matchMedia('(max-width:560px)').matches;b.animate([{transform:'translateY(-46px)',opacity:0},{transform:'none',opacity:1}],{duration:320,easing:'ease-out'});b.querySelector('.rw-links').animate([{transform:schmal?'rotateX(-100deg)':'rotateY(100deg)'},{transform:'none'}],{duration:620,delay:160,fill:'backwards',easing:'cubic-bezier(.3,.8,.4,1)'})}
  feld.scrollIntoView({block:'nearest',behavior:ruhig?'instant':'smooth'})};
 knoepfe.forEach(k=>k.onclick=()=>nimm(k));addEventListener('zugangoffen',()=>{weg();knoepfe.forEach(k=>k.classList.remove('rw-gesperrt'))});alle('.rw-zurueck').forEach(z=>z.onclick=()=>{const k=da;weg();if(k)k.focus({preventScroll:true})});alle('.rw-start').forEach(s=>s.onclick=()=>rek.classList.contains('rw-spielt')?still():spiel());addEventListener('hashchange',()=>setTimeout(()=>{if(ist&&!feld.offsetHeight)still()},80))});
// Merkliste: im Entwurf nur auf diesem Gerät, später im eigenen Zugang
{let L=[];try{L=JSON.parse(localStorage.getItem('coachery-merkliste'))||[]}catch(e){}const zeig=()=>$$('[data-merk]').forEach(b=>{const an=L.includes(b.dataset.merk);b.setAttribute('aria-pressed',an);b.lastElementChild.textContent=an?'Gemerkt':'Merken';const r=document.querySelector(`[data-rw="${b.dataset.merk}"]`);if(r)r.classList.toggle('rw-gemerkt',an)});
 document.addEventListener('click',e=>{const b=e.target.closest&&e.target.closest('[data-merk]');if(!b)return;const k=b.dataset.merk;L=L.includes(k)?L.filter(x=>x!==k):[...L,k];try{localStorage.setItem('coachery-merkliste',JSON.stringify(L))}catch(x){}zeig()});addEventListener('merkneu',zeig);zeig()}
addEventListener('zugangoffen',()=>document.documentElement.classList.add('zugang-offen'));
// Karteikasten: Deckel auf, Register steigen heraus, Karte nach vorn
$$('.kx').forEach(w=>{const k=w.querySelector('.kx-kasten'),r=w.querySelector('.kx-register'),raum=w.querySelector('.kx-raum'),c=w.querySelector('.kx-karte'),hin=w.querySelector('.rw-hinweis'),tx=JSON.parse(decodeURIComponent(w.dataset.erste)),R=[...w.querySelectorAll('.kx-reiter')];
 const stell=(auf,still)=>{k.setAttribute('aria-expanded',auf);k.lastElementChild.textContent=auf?'Kasten schliessen':'Kasten öffnen';if(!auf){c.hidden=true;hin.hidden=false;R.forEach(x=>x.setAttribute('aria-pressed',false))}const H=raum.offsetHeight;raum.hidden=!auf;if(still||ruhig||!raum.animate)return;if(auf){const h=raum.offsetHeight;raum.animate([{height:'0px'},{height:h+'px'}],{duration:620,easing:'cubic-bezier(.25,.9,.35,1)'});r.animate([{transform:`translateY(${h}px)`},{transform:'none'}],{duration:620,easing:'cubic-bezier(.25,.9,.35,1)'})}};
 stell(false,true);k.onclick=()=>stell(raum.hidden);
 R.forEach((x,i)=>x.onclick=()=>{R.forEach(y=>y.setAttribute('aria-pressed',y===x));c.querySelector('.kx-oben b').textContent=x.textContent+'.';c.querySelector('.kx-erste').innerHTML=tx[i]||'';const m=c.querySelector('[data-merk]');m.dataset.merk='register-'+i;dispatchEvent(new Event('merkneu'));hin.hidden=true;c.hidden=false;if(!ruhig&&c.animate)c.animate([{transform:'translateY(46px) rotate(-1.4deg)',opacity:0},{transform:'translateY(-8px)',opacity:1,offset:.7},{transform:'none'}],{duration:480,easing:'cubic-bezier(.3,.8,.4,1)'});const b=c.getBoundingClientRect();if(b.top>innerHeight*.7||b.top<0)c.scrollIntoView({block:'start',behavior:ruhig?'instant':'smooth'})})});
// Nachklang: die Platte dreht langsam aus, dabei taucht eine Frage auf
$$('.nk').forEach(w=>{const F=JSON.parse(decodeURIComponent(w.dataset.fragen)),p=w.querySelector('.nk-platte'),s=p.firstElementChild,f=w.querySelector('.nk-frage');let n=0,lauf=null;const dreh=neu=>{if(neu){n=(n+1)%F.length;f.textContent=F[n]}if(ruhig||!s.animate)return;if(lauf)lauf.cancel();lauf=s.animate([{transform:'rotate(0deg)'},{transform:'rotate(1080deg)'}],{duration:9000,easing:'cubic-bezier(.08,.6,.2,1)'});f.animate([{opacity:0,transform:'translateY(14px)'},{opacity:1,transform:'none'}],{duration:900,delay:neu?200:900,fill:'backwards',easing:'ease-out'})};p.onclick=()=>dreh(true);
 if(!ruhig&&'IntersectionObserver'in window){const io=new IntersectionObserver(l=>{if(l.some(x=>x.isIntersecting)){io.disconnect();dreh(false)}},{threshold:.5});io.observe(p)}});
'''
