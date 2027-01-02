# Der begehbare Laden: jede Detailseite hat ihr eigenes Möbel. Die Hängetafel gibt es nur auf der Startseite.
# Unterwägs = Wegweiser, Workshops = Faltblätter, Supervision = Karteikasten, Für Coaches = Kommode, Zu Gast = Plattenständer
from urllib.parse import quote
from angebote import ANGEBOTE, MAIL

offen = lambda x: f'<span class="tv"><small>{x}</small></span>'
text = lambda v: offen(v[7:]) if v.startswith('OFFEN: ') else v


def reihen(k):
    """alle Angaben zu einem Angebot als (Überschrift, Inhalt)"""
    o = ANGEBOTE[k]
    if 'reihen' in o:
        return [(r[0], text(r[1]) + (offen(r[2]) if len(r) > 2 else '')) for r in o['reihen']]
    r = [('Für wen', text(o['ziel']))]
    if k == 'im-wald':
        r.append(('Was passiert', f'<p>{o["anlass"]}</p><p>{o["ablauf"]}</p>'))
    else:
        if 'schild' in o:
            r.insert(0, ('Darum gehts', text(o['anlass'])))
        r.append((o.get('wie', 'Was passiert'), text(o['ablauf'])))
    if 'modelle' in o:
        r.append(('Modelle', ''.join(f'<p><b>{a}</b><br>{b}</p>' for a, b in o['modelle'])))
    if 'liste' in o:
        r.append((o['liste'], '<ul class="mb-punkte">' + ''.join(f'<li>{x}</li>' for x in o['aufgaben']) + '</ul>'))
    if 'hinweis' in o:
        r.append(('Vertraulichkeit', f'<i>{o["hinweis"][1]}</i>' + offen(o['hinweis'][0])))
    return r


def stand(k):
    o = ANGEBOTE[k]
    return f'<p class="mb-anfrage"><span class="stand {o["status"][0]}">{o.get("etikett", o["status"][1])}</span></p>'


def anfrage(k):
    o = ANGEBOTE[k]
    art, wort = o['status']
    quer = f'<p class="querlink"><a href="#{o["quer"][0]}">{o["quer"][1]}</a></p>' if 'quer' in o else ''
    return (f'<p class="mb-anfrage"><a class="btn" href="{o.get("link") or f"mailto:{MAIL}?subject=" + quote(o["betreff"])}">{o["knopf"]}</a><span class="stand {art}">{o.get("etikett", wort)}</span></p>' + quer)


def angaben(k, weg=(), knopf=True):
    """ruhige Liste ohne Möbel"""
    return '<div class="mb-reihen">' + ''.join(f'<div><h3>{a}</h3><div>{b}</div></div>' for a, b in reihen(k) if a not in weg) + '</div>' + (anfrage(k) if knopf else stand(k))


# ---------- Wegweiser ----------
def wegweiser(ks):
    schilder = blaetter = ''
    for i, k in enumerate(ks):
        o = ANGEBOTE[k]
        links = i % 2 == 0
        form = 'M34 5H328Q335 5 335 12V76Q335 83 328 83H34L5 44Z'
        maser = 'M52 24H210M236 24H318M44 63H128M150 63H322'
        schilder += (f'<li class="{"wg-links" if links else "wg-rechts"}" id="{k}"><button type="button" data-zeigt="blatt-{k}" aria-controls="blatt-{k}" aria-expanded="false"><svg viewBox="0 0 340 88" aria-hidden="true"><g{"" if links else " transform=\"translate(340 0) scale(-1 1)\""}>'
                     f'<path d="{form}" transform="translate(0 4)" fill="#b9512b"/><path d="{form}" fill="#ff8f66"/><path d="{maser}" fill="none" stroke="#e5734a" stroke-width="2.500" stroke-linecap="round"/><circle cx="170" cy="18" r="4" fill="#083f49"/><circle cx="170" cy="70" r="4" fill="#083f49"/></g></svg><span>{o["schild"]}</span></button></li>')
        blaetter += f'<article class="mb-blatt wg-blatt" id="blatt-{k}"><h2>{o["schild"]}</h2><p class="lead">{o["darunter"]}</p>{angaben(k)}</article>'
    return (f'<div class="wg" data-moebel="wegweiser"><div class="wg-stand"><svg class="wg-pfosten" data-bild="wg-pfosten" viewBox="0 0 420 560" aria-hidden="true"></svg><ul>{schilder}</ul></div>'
            f'<div class="mb-feld"><p class="mb-hinweis"><i>(Wohin gehen wir?)</i></p>{blaetter}</div></div>')


# ---------- Faltblatt ----------
def faltblatt(k, bild, um=False):
    o = ANGEBOTE[k]
    felder = ''.join(f'<section class="fb-feld"><h3>{a}</h3><div>{b}</div>{anfrage(k) if a == "Rahmen" else ""}</section>' for a, b in reihen(k))
    return (f'<article class="fb{" fb-zwei" if um else ""}" id="{k}" data-moebel="faltblatt"><div class="fb-karte"><button type="button" class="fb-deckel" data-zeigt="falt-{k}" aria-controls="falt-{k}" aria-expanded="false">{bild}'
            f'<span class="fb-titel">{o["schild"]}</span><span class="fb-unter">{o["darunter"]}</span><span class="fb-knopf"><b>Auffalten</b><svg viewBox="0 0 46 30" aria-hidden="true"><path d="M3 7L16 3V23L3 27ZM16 3L30 7V27L16 23M30 7L43 3V23L30 27" fill="none" stroke="currentColor" stroke-width="3" stroke-linejoin="round"/></svg></span></button>'
            f'<div class="fb-innen" id="falt-{k}">{felder}</div></div></article>')


# ---------- Karteikasten ----------
def kartei(ks, schild):
    reiter = karten = ''
    for i, k in enumerate(ks):
        o = ANGEBOTE[k]
        reiter += f'<li id="{k}"><button type="button" class="kk-reiter kk-f{i}" data-zeigt="karte-{k}" aria-controls="karte-{k}" aria-expanded="{"true" if not i else "false"}">{o["titel"]}</button></li>'
        karten += f'<article class="mb-blatt kk-karte kk-f{i}" id="karte-{k}"><h2>{o["titel"]}</h2><p class="wgross">{o["anlass"]}</p>{angaben(k)}</article>'
    return f'<div class="kk" data-moebel="kartei"><ul class="kk-register">{reiter}</ul><div class="kk-karten">{karten}</div><div class="kk-front" aria-hidden="true"><span>{schild}</span></div></div>'


# ---------- Kommode ----------
def kommode(k):
    laden = ''
    for i, (a, b) in enumerate(reihen(k)):
        laden += (f'<li class="sk-lade sk-f{i % 3}"><button type="button" data-zeigt="lade-{k}-{i}" aria-controls="lade-{k}-{i}" aria-expanded="false"><span class="sk-schild">{a}</span><span class="sk-knauf" aria-hidden="true"></span></button>'
                  f'<div class="sk-innen" id="lade-{k}-{i}"><div>{b}</div></div></li>')
    return f'<div class="sk" data-moebel="kommode"><div class="sk-korpus"><ul>{laden}</ul></div><div class="sk-fuesse" aria-hidden="true"><i></i><i></i></div></div>'


# ---------- Plattenständer ----------
_ring = lambda r, f, w=7: f'<circle cx="150" cy="150" r="{r}" fill="none" stroke="{f}" stroke-width="{w}"/>'
COVER = [
    ('#083f49', '#fffaf4', '<circle cx="188" cy="108" r="58" fill="#ffd2bf"/><circle cx="212" cy="92" r="52" fill="#083f49"/><path d="M0 214Q38 194 75 214T150 214 225 214 300 214M0 242Q38 222 75 242T150 242 225 242 300 242" fill="none" stroke="#7cc8c3" stroke-width="8"/>'),
    ('#fbd5cb', '#083f49', ''.join(f'<path d="M{150 - r} 205V{150}A{r} {r} 0 0 1 {150 + r} 150V{205 + (r % 3) * 9}" fill="none" stroke="#ff7d9b" stroke-width="8" stroke-linecap="round"/>' for r in (18, 38, 58, 78, 98))),
    ('#ff8f66', '#083f49', _ring(32, '#083f49') + _ring(62, '#fffaf4') + _ring(92, '#083f49') + '<circle cx="150" cy="150" r="13" fill="#083f49"/>'),
    ('#7cc8c3', '#083f49', '<circle cx="116" cy="150" r="66" fill="#fffaf4"/><circle cx="184" cy="150" r="66" fill="#ff8f66"/><path d="M150 93.500A66 66 0 0 1 150 206.500A66 66 0 0 1 150 93.500Z" fill="#083f49"/>'),
    ('#fffaf4', '#083f49', ''.join(f'<path d="M150 146C120 88 46 94 46 146S120 204 150 146 254 94 254 146 180 204 150 146Z" fill="none" stroke="{f}" stroke-width="{w}" stroke-linejoin="round"/>' for f, w in (('#083f49', 34), ('#ff8f66', 23)))),
    ('#b9e2de', '#083f49', '<ellipse cx="150" cy="176" rx="104" ry="44" fill="none" stroke="#fffaf4" stroke-width="15"/><ellipse cx="150" cy="176" rx="104" ry="44" fill="none" stroke="#d3c4a5" stroke-width="3" stroke-dasharray="4 11"/><rect x="128" y="92" width="44" height="88" rx="10" fill="#083f49"/>'),
    ('#f3bfb1', '#083f49', '<path d="M40 104Q96 82 150 106Q204 82 260 104V206Q204 186 150 210Q96 186 40 206Z" fill="#fffaf4" stroke="#083f49" stroke-width="6" stroke-linejoin="round"/><path d="M150 106V210M62 128Q100 116 130 128M62 152Q100 140 130 152M170 128Q204 116 238 128M170 152Q204 140 238 152" fill="none" stroke="#083f49" stroke-width="5" stroke-linecap="round"/>'),
]


def plattenstaender(k):
    o = ANGEBOTE[k]
    platten = ''
    for i, x in enumerate(o['aufgaben']):
        grund, schrift, bild = COVER[i % len(COVER)]
        platten += (f'<li><button type="button" class="pl-cover" aria-label="{x}"><svg class="pl-scheibe" viewBox="0 0 300 300" aria-hidden="true"><circle cx="150" cy="150" r="142" fill="#04252b"/><g fill="none" stroke="#5b9aa1" stroke-width="1.500" opacity=".7"><circle cx="150" cy="150" r="126"/><circle cx="150" cy="150" r="108"/><circle cx="150" cy="150" r="90"/><circle cx="150" cy="150" r="72"/></g><circle cx="150" cy="150" r="46" fill="{grund}"/><circle cx="150" cy="150" r="7" fill="#04252b"/></svg>'
                    f'<span class="pl-huelle" style="--g:{grund};--s:{schrift}"><svg viewBox="0 40 300 200" aria-hidden="true">{bild}</svg><b>{x}</b></span></button></li>')
    return (f'<div class="pl" data-moebel="platten"><h2>{o["liste"]}</h2><div class="pl-stand"><ul>{platten}</ul><div class="pl-leiste" aria-hidden="true"></div></div>'
            f'<div class="pl-regie"><button type="button" class="pl-zur" aria-label="Zurückblättern"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4L7 12L15 20"/></svg></button><p role="status"><b></b><span class="tv"><small>Gast und Datum</small></span></p><button type="button" class="pl-vor" aria-label="Weiterblättern"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 4L17 12L9 20"/></svg></button></div></div>')


CSS = '''
/* Möbel der Detailseiten */
.mb-blatt[hidden],.sk-innen[hidden],.fb-innen[hidden]{display:none}.mb-reihen{display:grid;margin-top:26px}.mb-reihen>div{display:grid;grid-template-columns:148px minmax(0,1fr);gap:4px 26px;padding:18px 0;border-top:2px solid #083f4922}.mb-reihen h3{margin:0;font:800 20px/1.25 Bricolage,sans-serif;letter-spacing:-.025em}.mb-reihen p,.fb-feld p,.sk-innen p{margin:0;max-width:none}.mb-reihen p+p,.fb-feld p+p,.sk-innen p+p{margin-top:12px}.mb-reihen .tv,.fb-feld .tv,.sk-innen .tv{display:block;margin-top:10px}.mb-reihen .tv:first-child{margin-top:0}
.mb-punkte{list-style:none;margin:0;padding:0}.mb-punkte li{position:relative;padding:7px 0 7px 24px}.mb-punkte li:before{content:"";position:absolute;left:2px;top:16px;width:11px;height:11px;border-radius:50%;background:#ff8f66}
.mb-anfrage{display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;margin:26px 0 0!important}.mb-anfrage .btn{margin:0}.mb-hinweis{margin:0;font:800 clamp(25px,2.7vw,40px)/1.12 Bricolage,sans-serif;letter-spacing:-.034em}.mb-blatt h2{margin:0;font-size:clamp(34px,4vw,60px)}.mb-blatt .lead{margin-top:12px}.mb-feld{scroll-margin:96px}
@media(max-width:1100px){.wg .mb-reihen>div{grid-template-columns:minmax(0,1fr)}}@media(max-width:560px){.mb-reihen>div{grid-template-columns:minmax(0,1fr)}}
/* Wegweiser */
.wg-band{overflow:clip}.wg{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:clamp(26px,5vw,84px);align-items:start}.mb-feld>.mb-hinweis{padding-top:clamp(0px,7vw,104px)}.wg-stand{position:relative;width:min(100%,460px);margin:0 auto}.wg-pfosten{display:block;width:100%;height:auto;overflow:visible}.wg-stand ul{position:absolute;inset:7% 0 auto;list-style:none;margin:0;padding:0;display:grid;gap:clamp(8px,1vw,14px)}.wg-stand li{width:76%;scroll-margin-top:110px}.wg-rechts{justify-self:end}
.wg-stand button{appearance:none;position:relative;display:block;width:100%;margin:0;padding:0;border:0;background:none;color:#083f49;cursor:pointer;-webkit-tap-highlight-color:transparent;transform:rotate(-2.6deg);transform-origin:66% 50%;transition:transform .35s cubic-bezier(.3,1.5,.5,1)}.wg-rechts button{transform:rotate(2.2deg);transform-origin:34% 50%}.wg-stand li:nth-child(3) button{transform:rotate(-1deg)}.wg-stand button svg{display:block;width:100%;height:auto;overflow:visible}.wg-stand button span{position:absolute;inset:0 4% 4% 12%;display:flex;align-items:center;justify-content:center;font:800 clamp(25px,2.5vw,36px)/1 Bricolage,sans-serif;letter-spacing:-.04em}.wg-rechts button span{inset:0 12% 4% 4%}
.wg-stand button:focus-visible{outline:3px solid #083f49;outline-offset:3px;border-radius:12px}@media(hover:hover){.wg-links button:hover{transform:rotate(-4deg) translateX(-8px)}.wg-rechts button:hover{transform:rotate(3.6deg) translateX(8px)}.wg-stand li:nth-child(3) button:hover{transform:rotate(-3deg) translateX(-8px)}}.wg-links button[aria-expanded=true]{transform:rotate(0) translateX(-12px)!important}.wg-rechts button[aria-expanded=true]{transform:rotate(0) translateX(12px)!important}.wg-stand [aria-expanded=true] svg g>path:nth-child(2){fill:#ffb296}
/* Faltblatt */
.fb-tisch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3.4vw,56px);align-items:start}.fb{scroll-margin-top:30px;min-width:0}.fb-karte{position:relative;perspective:1600px}.fb-deckel{appearance:none;position:relative;z-index:1;display:flex;flex-direction:column;align-items:flex-start;width:100%;min-height:clamp(430px,38vw,520px);margin:0;padding:26px clamp(24px,2.6vw,38px) 30px;border:0;border-radius:4px;background:var(--puder);color:#083f49;text-align:left;font:inherit;cursor:pointer;-webkit-tap-highlight-color:transparent}.fb-zwei .fb-deckel{background:#fffaf4}.fb-deckel>svg{display:block;width:100%;height:clamp(190px,18vw,250px);margin:auto 0 22px}.fb-deckel .finger{width:auto;max-width:100%;margin-inline:auto}
.fb-titel{font:800 clamp(34px,4vw,60px)/.98 Bricolage,sans-serif;letter-spacing:-.045em}.fb-unter{margin-top:12px;font-size:clamp(17px,1.4vw,21px);line-height:1.4}.fb-knopf{display:inline-flex;align-items:center;gap:12px;margin-top:24px;padding:11px 20px 12px;border-radius:99px;background:#083f49;color:#fffaf4;font-size:18px}.fb-knopf svg{width:38px;height:auto}.fb-deckel:focus-visible{outline:3px solid #ff8f66;outline-offset:4px}
.fb:not(.fb-auf) .fb-karte:before,.fb:not(.fb-auf) .fb-karte:after{content:"";position:absolute;inset:10px -9px -9px 9px;border-radius:4px;background:#fff1e6}.fb:not(.fb-auf) .fb-karte:before{inset:20px -18px -18px 18px;background:#ffd2bf}@media(hover:hover){.fb:not(.fb-auf) .fb-deckel{transition:transform .3s;transform-origin:0 50%}.fb:not(.fb-auf) .fb-deckel:hover{transform:rotateY(-9deg)}}
.fb.fb-auf{grid-column:1/-1}.fb.fb-auf .fb-karte{display:grid;grid-template-columns:repeat(3,minmax(0,1fr))}.fb.fb-auf .fb-deckel{min-height:0;height:100%}.fb.fb-auf .fb-innen{display:contents}.fb-feld{padding:30px clamp(20px,2.3vw,34px) 34px;background:#fffaf4;backface-visibility:hidden}.fb-feld h3{margin:0 0 12px;font:800 clamp(24px,2.1vw,31px)/1.06 Bricolage,sans-serif;letter-spacing:-.036em}.fb-feld:nth-child(odd){background:#fff1e6}.fb-feld{box-shadow:inset 2px 0 0 #083f4914}.fb-innen .fb-feld:nth-child(n+3){border-top:2px solid #083f4914}
@media(max-width:1000px){.fb.fb-auf .fb-karte{grid-template-columns:repeat(2,minmax(0,1fr))}.fb-feld:nth-child(odd){background:#fffaf4}.fb-feld:nth-child(4n+2),.fb-feld:nth-child(4n+3){background:#fff1e6}}
@media(max-width:700px){.fb:not(.fb-auf){padding-right:13px}.fb:not(.fb-auf) .fb-karte:after{inset:6px -6px -6px 6px}.fb:not(.fb-auf) .fb-karte:before{inset:12px -12px -12px 12px}.fb-tisch{grid-template-columns:minmax(0,1fr);gap:44px}.fb.fb-auf .fb-karte{display:block}.fb-deckel{min-height:400px}.fb.fb-auf .fb-deckel{height:auto}.fb-feld,.fb-innen .fb-feld:nth-child(n+3){border-top:0;box-shadow:none;padding:30px 30px 32px}.fb-feld:nth-child(odd){background:#fff1e6;clip-path:polygon(0 0,100% 0,calc(100% - 11px) 100%,11px 100%)}.fb-feld:nth-child(even){background:#fffaf4;clip-path:polygon(11px 0,calc(100% - 11px) 0,100% 100%,0 100%)}}
/* Karteikasten */
.kk{max-width:960px;margin:0 auto}.kk-register{position:relative;display:flex;gap:10px;list-style:none;margin:0;padding:0 clamp(14px,3vw,40px)}.kk-register li{scroll-margin-top:40px;min-width:0}.kk-reiter{appearance:none;margin:0;min-height:62px;padding:14px clamp(14px,2vw,28px) 18px;border:0;border-radius:14px 14px 0 0;color:#083f49;font:800 clamp(18px,1.9vw,27px)/1.08 Bricolage,sans-serif;letter-spacing:-.03em;text-align:left;cursor:pointer;transform:translateY(10px);transition:transform .25s;-webkit-tap-highlight-color:transparent}.kk-f0{background:var(--wasser)}.kk-f1{background:var(--puder)}.kk-reiter[aria-expanded=true]{transform:none;position:relative;z-index:3}@media(hover:hover){.kk-reiter:hover{transform:translateY(2px)}}.kk-reiter:focus-visible{outline:3px solid #ff8f66;outline-offset:3px}
.kk-karten{position:relative;z-index:2}.kk-karten:before{content:"";position:absolute;z-index:-1;inset:-1px 14px 20px;transform:translate(13px,-9px) rotate(.7deg);border-radius:16px;background:var(--puder)}.kk.kk-1 .kk-karten:before{background:var(--wasser)}.kk-karte{padding:clamp(28px,4vw,58px) clamp(22px,4.4vw,62px) clamp(84px,8vw,112px);border-radius:16px}.kk-karte .wgross{margin-top:20px}.kk-karte .mb-reihen>div{border-color:#083f4933}
.kk-front{position:relative;z-index:4;height:86px;margin:-54px clamp(-16px,-1.2vw,-6px) 0;border-radius:10px 10px 16px 16px;background:#083f49;display:flex;align-items:center;justify-content:center}.kk-front span{color:#fffaf4;font:800 clamp(16px,1.5vw,20px)/1.1 Bricolage,sans-serif;letter-spacing:-.02em}
/* Kommode */
.sk{width:100%}.sk-korpus{padding:16px;border-radius:16px 16px 8px 8px;background:#083f49}.sk-korpus:before{content:"";display:block;height:14px;margin:-16px -28px 14px;border-radius:8px;background:#0f505c}.sk ul:not(.mb-punkte){list-style:none;margin:0;padding:0;display:grid;gap:12px}.sk-lade{display:flex;flex-direction:column-reverse;border-radius:8px;background:#04252b}.sk-lade>button{appearance:none;position:relative;display:flex;flex-direction:column;align-items:center;gap:14px;width:100%;margin:0;padding:20px 18px 22px;border:0;border-radius:8px;background:var(--f);color:#083f49;cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .3s cubic-bezier(.3,1.4,.5,1)}.sk-f0{--f:#b9e2de}.sk-f1{--f:#fbd5cb}.sk-f2{--f:#e4f4f1}.sk-schild{padding:9px 20px 10px;border-radius:5px;background:#fffaf4;box-shadow:0 0 0 3px #083f49;font:800 clamp(18px,1.6vw,23px)/1.1 Bricolage,sans-serif;letter-spacing:-.025em}
.sk-knauf{width:36px;height:36px;border-radius:50%;background:radial-gradient(circle at 36% 32%,#ffd2bf 0 13%,#ff8f66 14% 74%,#b9512b 75%)}.sk-lade>button[aria-expanded=true]{transform:scale(1.035);box-shadow:0 10px 0 #04252b}.sk-lade>button:focus-visible{outline:3px solid #ff8f66;outline-offset:3px}@media(hover:hover){.sk-lade>button:hover{transform:translateY(5px) scale(1.015)}}.sk-innen{overflow:clip}.sk-innen>div{margin:0 12px;padding:24px 22px 26px;background:#fffaf4;border-radius:0 0 4px 4px}.sk-fuesse{display:flex;justify-content:space-between;padding:0 34px}.sk-fuesse i{width:20px;height:38px;background:#ff8f66;clip-path:polygon(0 0,100% 0,72% 100%,28% 100%)}
/* Plattenständer */
.pl{text-align:center}.pl h2{margin:0}.pl-stand{position:relative;height:clamp(330px,34vw,430px);margin-top:clamp(20px,3vw,44px);overflow:clip;overflow-clip-margin:30px;touch-action:pan-y}.pl ul{list-style:none;margin:0;padding:0}.pl li{position:absolute;left:50%;bottom:34px;width:clamp(218px,24vw,310px);aspect-ratio:1;margin-left:calc(clamp(218px,24vw,310px)/-2);transition:transform .45s cubic-bezier(.3,.9,.4,1);transform-origin:50% 100%}.pl-cover{appearance:none;position:relative;display:block;width:100%;height:100%;margin:0;padding:0;border:0;background:none;cursor:pointer;-webkit-tap-highlight-color:transparent}.pl-scheibe{position:absolute;inset:3%;width:94%;height:94%;transition:transform .5s .12s cubic-bezier(.3,1.1,.4,1)}.pl-huelle{position:absolute;inset:0;display:flex;flex-direction:column;justify-content:space-between;padding:0 0 30px;border-radius:5px;background:var(--g);color:var(--s);box-shadow:0 0 0 2.5px #083f49;overflow:hidden}.pl-huelle svg{display:block;width:100%;height:auto}.pl-huelle b{display:block;padding:0 16px;text-align:left;font:800 clamp(17px,1.55vw,22px)/1.1 Bricolage,sans-serif;letter-spacing:-.03em;text-wrap:balance}.pl li.vorn .pl-scheibe{transform:translateY(-27%) rotate(24deg)}.pl-cover:focus-visible{outline:none}.pl-cover:focus-visible .pl-huelle{box-shadow:0 0 0 5px #ff8f66}
.pl-leiste{position:absolute;z-index:60;left:50%;bottom:0;width:min(100%,820px);height:46px;transform:translateX(-50%);border-radius:10px;background:#083f49;pointer-events:none}.pl-leiste:before,.pl-leiste:after{content:"";position:absolute;top:16px;width:14px;height:14px;border-radius:50%;background:#ff8f66}.pl-leiste:before{left:20px}.pl-leiste:after{right:20px}
.pl-regie{display:flex;align-items:center;justify-content:center;gap:18px;margin-top:24px}.pl-regie p{margin:0;width:min(100%,430px);min-height:92px;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}.pl-regie b{font:800 clamp(20px,1.8vw,26px)/1.12 Bricolage,sans-serif;letter-spacing:-.03em;text-wrap:balance}.pl-regie button{appearance:none;flex:none;width:54px;height:54px;margin:0;padding:0;border:0;border-radius:50%;background:#ff8f66;cursor:pointer}.pl-regie button svg{display:block;width:26px;margin:auto}.pl-regie path{fill:none;stroke:#083f49;stroke-width:3.4;stroke-linecap:round;stroke-linejoin:round}.pl-regie button:focus-visible{outline:3px solid #083f49;outline-offset:3px}
.pl-paar{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(26px,5vw,84px);align-items:start}@media(max-width:800px){.wg,.pl-paar{grid-template-columns:minmax(0,1fr)}.mb-feld>.mb-hinweis{padding-top:0;text-align:center}}@media(max-width:340px){.sk-innen>div{margin-inline:6px;padding-inline:14px}}
'''

JS = r'''// Möbel der Detailseiten: ein Gegenstand antippen, der passende Inhalt geht auf
$$('[data-moebel]').forEach(w=>{const art=w.dataset.moebel,alle=q=>[...w.querySelectorAll(q)],ruck=(e,k,o)=>{if(!ruhig&&e.animate)e.animate(k,o)};
 if(art==='platten'){const l=alle('li'),name=w.querySelector('.pl-regie b');let v=0;const stell=(sag=1)=>{l.forEach((x,i)=>{const d=i-v,a=Math.abs(d);x.classList.toggle('vorn',!d);x.style.zIndex=50-a;x.style.transform=d?`translateX(${Math.sign(d)*(18+a*13)}%) translateY(${-2-a*1.5}%) rotate(${Math.sign(d)*(1+a)}deg) scale(${1-a*.05})`:'none';x.firstElementChild.tabIndex=d?-1:0});if(sag)name.textContent=l[v].firstElementChild.getAttribute('aria-label')},geh=n=>{v=(n+l.length)%l.length;stell()};
  l.forEach((x,i)=>x.firstElementChild.onclick=()=>geh(i===v?v+1:i));w.querySelector('.pl-zur').onclick=()=>geh(v-1);w.querySelector('.pl-vor').onclick=()=>geh(v+1);const s=w.querySelector('.pl-stand');let x0=null;s.addEventListener('pointerdown',e=>x0=e.clientX);s.addEventListener('pointerup',e=>{if(x0!==null&&Math.abs(e.clientX-x0)>40){const r=e.clientX<x0?1:-1;geh(v+r);addEventListener('click',c=>{c.stopPropagation();c.preventDefault()},{capture:true,once:true});setTimeout(()=>dispatchEvent(new Event('click')),0)}x0=null});v=Math.floor(l.length/2);stell();return}
 const K=alle('[data-zeigt]'),blatt=k=>document.getElementById(k.dataset.zeigt),feld=w.querySelector('.mb-feld'),hin=w.querySelector('.mb-hinweis');
 const zu=k=>{k.setAttribute('aria-expanded',false);blatt(k).hidden=true;if(art==='faltblatt'){w.classList.remove('fb-auf');w.querySelector('.fb-knopf b').textContent='Auffalten'}};
 const auf=(k,still)=>{const b=blatt(k);if(k.getAttribute('aria-expanded')==='true'&&!b.hidden){if(art==='kartei')return;zu(k);if(hin)hin.hidden=false;return}
  if(art!=='faltblatt')K.forEach(x=>x!==k&&zu(x));k.setAttribute('aria-expanded',true);b.hidden=false;if(hin)hin.hidden=true;if(still)return;
  if(art==='wegweiser'){ruck(k.firstElementChild,[{transform:'rotate(0)'},{transform:'rotate(5deg)'},{transform:'rotate(-3deg)'},{transform:'rotate(1.5deg)'},{transform:'none'}],{duration:900,easing:'ease-out'});ruck(b,[{transform:'translateX(-34px)',opacity:0},{transform:'none',opacity:1}],{duration:420,easing:'ease-out'});const r=feld.getBoundingClientRect();if(r.top>innerHeight*.72||r.top<0)feld.scrollIntoView({block:'start',behavior:ruhig?'instant':'smooth'})}
  if(art==='faltblatt'){w.classList.add('fb-auf');k.querySelector('.fb-knopf b').textContent='Zusammenfalten';const schmal=innerWidth<=700,sp=innerWidth<=1000?2:3;[...b.children].forEach((f,i)=>{const neu=schmal||(i+1)%sp===0;f.style.transformOrigin=neu?'50% 0':'0 50%';ruck(f,[{transform:neu?'perspective(1400px) rotateX(-92deg)':'perspective(1400px) rotateY(92deg)',opacity:.2},{opacity:1,offset:.3},{transform:'none',opacity:1}],{duration:460,delay:i*230,fill:'backwards',easing:'cubic-bezier(.3,.7,.35,1)'})});const r=w.getBoundingClientRect();if(r.top<0||r.top>innerHeight*.4)w.scrollIntoView({block:'start',behavior:ruhig?'instant':'smooth'})}
  if(art==='kartei'){w.classList.toggle('kk-1',K.indexOf(k)===1);ruck(b,[{transform:'translate(13px,26px) rotate(.7deg)'},{transform:'translate(4px,-44px) rotate(-.6deg)',offset:.5},{transform:'none'}],{duration:620,easing:'cubic-bezier(.35,.8,.4,1)'})}
  if(art==='kommode'){const h=b.offsetHeight;ruck(b,[{height:'0px'},{height:h+'px'}],{duration:420,easing:'cubic-bezier(.25,.9,.35,1)'})}};
 K.forEach((k,i)=>{zu(k);k.onclick=()=>auf(k)});if(art==='kartei')auf(K[0],true);
 // eine Adresse wie #im-wald öffnet gleich das Passende
 const ziel=()=>{const h=location.hash.slice(1),k=h&&K.find(x=>(x.closest('[id]')||x).id===h);if(k&&blatt(k).hidden)auf(k)};addEventListener('hashchange',()=>setTimeout(ziel,ruhig?0:300));setTimeout(ziel,ruhig?0:500)});
'''
