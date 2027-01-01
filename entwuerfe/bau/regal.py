# Regale auf der Seite «für Coaches»: Kassetten mit Recorder, Hefte zum Aufschlagen.
# Inhalte hier ändern. <i>(…)</i> = Vorschlag, noch zu prüfen.  'fehlt' = hier braucht es noch Text oder Ton.  frei=True = ohne Registrierung offen.
import json

BREATH = [
    dict(id='box', frei=True, titel='Box Breathing', farbe='#ff8f66', schrift='#083f49',
         text='<i>(4 Sekunden einatmen, 4 halten, 4 ausatmen, 4 halten. Ein paar Runden genügen.)</i>',
         takt=[['Einatmen', 4], ['Halten', 4], ['Ausatmen', 4], ['Halten', 4]], fehlt='Gesprochene Anleitung als Aufnahme'),
    dict(id='ccb', titel='Conscious Connected Breathing', farbe='#fffaf4', schrift='#083f49',
         text='<i>(Ein- und Ausatmen gehen ohne Pause ineinander über, sanft und ohne Druck. Wenn dir schwindlig wird, atme normal weiter. Bei Herz-Kreislauf-Erkrankungen, Epilepsie oder in der Schwangerschaft vorher ärztlich abklären.)</i>',
         takt=[['Einatmen', 4], ['Ausatmen', 4]], fehlt='Gesprochene Anleitung als Aufnahme'),
]
WER = 'Name des Coachs und 1 Satz zur Person'
ACHTSAMKEIT = [
    dict(id='ankommen', titel='<i>(Ankommen)</i>', farbe='#083f49', schrift='#fffaf4', hoch=96,
         text='<i>(Spür beide Füsse am Boden. Nimm drei Dinge wahr, die du siehst, und zwei, die du hörst. Dann erst öffnest du die Tür.)</i>', fehlt='Übung in eigenen Worten, 5 bis 8 Sätze'),
    dict(id='bodyscan', titel='<i>(Bodyscan)</i>', farbe='#f3bfb1', schrift='#083f49', hoch=86,
         text='<i>(Geh mit der Aufmerksamkeit langsam von den Füssen bis zum Kopf. Nichts verändern, nur bemerken.)</i>', fehlt='Übung in eigenen Worten, 5 bis 8 Sätze'),
    dict(id='innehalten', titel='<i>(Innehalten)</i>', farbe='#7cc8c3', schrift='#083f49', hoch=92,
         text='<i>(Bevor du antwortest: einmal ausatmen. Was gehört zu mir, was gehört zu meinem Gegenüber?)</i>', fehlt='Übung in eigenen Worten, 5 bis 8 Sätze'),
]
COACHEES = [
    dict(id='erstgespraeche', titel='Erstgespräche', farbe='#ff8f66', schrift='#083f49', hoch=94,
         text='<i>(Was soll nach diesem Gespräch anders sein? Auftrag klären, Rahmen vereinbaren und gemeinsam entscheiden, ob es passt.)</i>', fehlt='Best Practice in eigenen Worten, 5 bis 8 Sätze'),
    dict(id='familiensetting', titel='Familiensetting', farbe='#083f49', schrift='#fffaf4', hoch=98,
         text='<i>(Wer spricht, wer schweigt, wer fehlt? Allen dieselbe Frage stellen und die Unterschiede stehen lassen.)</i>', fehlt='Best Practice in eigenen Worten, 5 bis 8 Sätze'),
]
offen = lambda x: f'<span class="tv"><small>{x}</small></span>'

RECORDER = '''<svg class="rw-rekorder" viewBox="0 0 360 262" aria-hidden="true"><path d="M70 62V34Q70 16 88 16H272Q290 16 290 34V62" fill="none" stroke="#083f49" stroke-width="13" stroke-linejoin="round"/><path d="M318 62L344 8" stroke="#5b9aa1" stroke-width="5" stroke-linecap="round"/><circle cx="345" cy="7" r="6" fill="#ff8f66"/>
<rect x="6" y="56" width="348" height="200" rx="26" fill="#083f49"/><rect x="18" y="68" width="324" height="176" rx="17" fill="none" stroke="#5b9aa1" stroke-width="2" opacity=".7"/>
<circle cx="93" cy="156" r="62" fill="#04252b"/><g class="rw-kegel"><circle cx="93" cy="156" r="48" fill="#7cc8c3"/><circle cx="93" cy="156" r="36" fill="none" stroke="#083f49" stroke-width="2" opacity=".45"/><circle cx="93" cy="156" r="17" fill="#ff8f66"/></g>
<rect x="170" y="88" width="160" height="104" rx="11" fill="#04252b"/><clipPath id="rwfenster"><rect x="170" y="88" width="160" height="104" rx="11"/></clipPath>
<g clip-path="url(#rwfenster)"><g class="rw-band"><rect x="176" y="94" width="148" height="92" rx="8" class="rw-huelle" fill="#ff8f66"/><rect x="186" y="102" width="128" height="58" rx="5" fill="#fffaf4"/><text class="rw-zeile1" x="250" y="117" font-size="12.500" text-anchor="middle" fill="#083f49"></text><text class="rw-zeile2" x="250" y="130" font-size="12.500" text-anchor="middle" fill="#083f49"></text>
<rect x="206" y="134" width="88" height="22" rx="11" fill="#083f49"/><g class="rw-spule"><circle cx="220" cy="145" r="8.500" fill="#fffaf4"/><path d="M220 138V152M213 145H227" stroke="#083f49" stroke-width="2.500"/></g><g class="rw-spule"><circle cx="280" cy="145" r="8.500" fill="#fffaf4"/><path d="M280 138V152M273 145H287" stroke="#083f49" stroke-width="2.500"/></g><path d="M206 186L212 168H288L294 186Z" fill="#083f49" opacity=".22"/></g></g>
<g class="rw-tasten"><rect x="172" y="204" width="46" height="22" rx="6" fill="#fffaf4"/><rect x="226" y="204" width="46" height="22" rx="6" fill="#b9e2de"/><rect x="280" y="204" width="46" height="22" rx="6" fill="#ff8f66"/><path d="M191 209.500V220.500L201 215Z" fill="#083f49"/><rect x="244" y="210" width="10" height="10" fill="#083f49"/></g></svg>'''


TASSE = '<svg class="rw-tasse" data-bild="rw-tasse" viewBox="-60 -130 130 136" aria-hidden="true"></svg>'


SCHLOSS = '<svg class="rw-schloss" viewBox="0 0 24 26" aria-hidden="true"><path d="M6.500 12V8A5.500 5.500 0 0 1 17.500 8V12" fill="none" stroke="currentColor" stroke-width="3"/><rect x="3" y="11" width="18" height="13" rx="3" fill="currentColor"/></svg>'


def ruecken(o, art):
    hoch = f'--h:{o["hoch"]}%;' if 'hoch' in o else ''
    zu = not o.get('frei')
    return f'<li><button type="button" class="rw-{art}{" rw-gesperrt" if zu else ""}" data-rw="{o["id"]}" aria-expanded="false" aria-controls="rw-{o["id"]}" style="{hoch}--f:{o["farbe"]};--s:{o["schrift"]}"><span>{o["titel"]}</span>{SCHLOSS + "<em>nach Registrierung</em>" if zu else ""}</button></li>'


def regal(thema, art, liste, rest=0):
    """ein Regal mit Rücken, darunter oder daneben das Feld, in dem die Übung aufgeht"""
    leer = ''.join(f'<li class="rw-frei" aria-hidden="true" style="--h:{h}%"></li>' for h in (88, 82, 90)[:rest])
    felder = ''
    for o in liste:
        if art == 'kassette':
            felder += (f'<div class="rw-blatt rw-ton" id="rw-{o["id"]}" hidden><h4>{o["titel"]}</h4>{"<span class='stand da'>Frei zugänglich</span>" if o.get("frei") else ""}<p class="rw-phase" aria-hidden="true"><b></b><span></span></p><p>{o["text"]}</p>{offen(o["fehlt"])}'
                       '<p class="wahl"><button type="button" class="btn rw-start">Nochmals hören</button><button type="button" class="btn hohl rw-zurueck">Zurück ins Regal</button></p></div>')
        else:
            felder += (f'<article class="rw-blatt rw-buch" id="rw-{o["id"]}" hidden><div class="rw-seite rw-links"><p class="rw-thema">{thema}</p><h4>{o["titel"]}</h4><p class="rw-wer">Erklärt von</p>{offen(WER)}</div>'
                       f'<div class="rw-seite rw-rechts"><p>{o["text"]}</p>{offen(o["fehlt"])}<button type="button" class="rw-zurueck rw-zu">Zurück ins Regal</button></div></article>')
    hinweis = '(Nimm eine Kassette heraus.)' if art == 'kassette' else '(Zieh ein Heft heraus.)'
    return (f'<div class="rw-platz" data-art="{art}"><div class="rw-regal"><h3>{thema}</h3><div class="rw-fach"><ul>{"".join(ruecken(o, art) for o in liste)}{leer}</ul>{RECORDER if art == "kassette" else "" if rest else TASSE}</div></div>'
            f'<div class="rw-feld"><p class="rw-hinweis"><i>{hinweis}</i></p>'
            f'<div class="rw-blatt rw-schranke" hidden>{SCHLOSS}<h4></h4><p>Dieses Werkzeug kann nach einer Registrierung genutzt werden.</p><p class="wahl"><a class="btn" href="#zugang">Zugang anfragen</a><button type="button" class="btn hohl rw-zurueck">Zurück ins Regal</button></p></div>{felder}</div></div>')


def html(stift):
    return ('<section class="band wasser rw-welt" id="instrument" data-auf="coaches"><div class="in">'
            f'<h2>Sein Instrument <span class="m">{stift}stimmen</span>.</h2><p class="lead">Best Practice zur Vorbereitung und bei sich ankommen.</p>'
            f'<div class="rw-zwei">{regal("Breath", "kassette", BREATH)}{regal("Achtsamkeit", "heft", ACHTSAMKEIT)}</div></div></section>'
            '<section class="band t-creme rw-welt" id="mit-coachees" data-auf="coaches"><div class="in"><h2>Best Practice für die Arbeit mit Coachees</h2>'
            f'<div class="rw-breit">{regal("Mit Coachees", "heft", COACHEES, 3)}</div></div></section>')


CSS = '''
/* Regale für Coaches */
.rw-gesperrt .rw-schloss{position:absolute;left:50%;bottom:13px;width:19px;height:auto;margin-left:-9.5px}.rw-heft.rw-gesperrt:after{bottom:44px}.rw-heft.rw-gesperrt span{padding-top:30px}.rw-kassette.rw-gesperrt .rw-schloss{bottom:4px;width:16px;margin-left:-8px;color:#fffaf4}.rw-gesperrt em{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}button:not(.rw-gesperrt)>.rw-schloss,button:not(.rw-gesperrt)>em{display:none}.rw-schranke{padding:26px clamp(20px,2.2vw,32px) 28px;border-radius:24px;background:#fffaf4}.rw-schranke>.rw-schloss{display:block;width:34px;height:auto;margin-bottom:16px;color:#ff8f66}.rw-ton .stand{margin-top:12px}
.rw-welt{overflow:clip}.rw-welt h2{max-width:14em}.rw-welt .lead{margin-top:22px}.rw-zwei{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3.4vw,56px);align-items:start;margin-top:clamp(34px,4vw,60px)}.rw-breit{margin-top:clamp(34px,4vw,60px)}.rw-breit .rw-platz{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(24px,3.4vw,56px);align-items:start}.rw-breit .rw-feld{margin-top:0}
.rw-regal{border:12px solid #083f49;border-top:0;border-radius:14px;background:#e4f4f1;overflow:hidden}.rw-regal h3{margin:0;padding:15px 20px 16px;background:#083f49;color:#fffaf4;text-align:center;font:800 clamp(24px,2.3vw,34px)/1 Bricolage,sans-serif;letter-spacing:-.035em}
.rw-fach{display:flex;align-items:flex-end;gap:clamp(10px,1.6vw,26px);height:clamp(262px,24vw,306px);padding:20px clamp(10px,1.4vw,22px) 0}.rw-fach ul{display:flex;align-items:flex-end;gap:5px;height:100%;list-style:none;margin:0;padding:0}.rw-fach li{display:flex;align-items:flex-end;height:100%}
.rw-kassette,.rw-heft{appearance:none;position:relative;display:flex;align-items:center;justify-content:center;width:54px;height:var(--h,96%);margin:0;padding:0;border:0;border-radius:6px 6px 0 0;background:var(--f);color:var(--s);cursor:pointer;-webkit-tap-highlight-color:transparent;transition:transform .28s cubic-bezier(.3,1.4,.5,1)}.rw-kassette span,.rw-heft span{writing-mode:vertical-rl;transform:rotate(180deg);font:700 16px/1.1 Bricolage,sans-serif;letter-spacing:-.02em;white-space:nowrap}
.rw-kassette{box-shadow:inset 0 0 0 3px #083f49,inset 0 -26px 0 #083f49,inset 0 16px 0 #083f49}.rw-kassette span{padding-top:24px;padding-bottom:12px;font-size:15px}
.rw-heft{width:58px;border-radius:7px 7px 2px 2px}.rw-heft:before,.rw-heft:after{content:"";position:absolute;left:0;right:0;height:3px;background:currentColor;opacity:.55}.rw-heft:before{top:18px}.rw-heft:after{bottom:18px}.rw-heft span{font-size:18px}
.rw-frei{width:54px}.rw-fach .rw-frei{height:var(--h);border:2.5px dashed #083f49;border-bottom:0;border-radius:7px 7px 0 0;opacity:.3;box-sizing:border-box}
@media(hover:hover){.rw-kassette:hover,.rw-heft:hover{transform:translateY(-10px)}}.rw-kassette:focus-visible,.rw-heft:focus-visible{outline:3px solid #ff8f66;outline-offset:2px}.rw-fach [aria-expanded=true]{transform:translateY(-16px);opacity:.28}
.rw-rekorder{flex:1;min-width:0;width:100%;max-width:400px;max-height:94%;margin-left:auto;height:auto;overflow:visible}.rw-rekorder text{font-family:Bricolage,sans-serif;font-weight:700}.rw-band{opacity:0}.rw-spielt .rw-band,.rw-liegt .rw-band{opacity:1}.rw-kegel{transform-box:fill-box;transform-origin:50% 50%}.rw-spule{transform-box:fill-box;transform-origin:50% 50%}
@media(prefers-reduced-motion:no-preference){.rw-spielt .rw-spule{animation:rwdreh 3.4s linear infinite}@keyframes rwdreh{to{transform:rotate(-360deg)}}}
.rw-tasse{display:block;width:clamp(96px,10vw,140px);height:auto;margin:0 auto}
.rw-feld{margin-top:22px;scroll-margin:110px}.rw-hinweis{margin:0;padding:22px 24px;border-radius:20px;border:2.5px dashed #083f4955;text-align:center}.rw-blatt[hidden]{display:none}.rw-blatt h4{margin:0;font:800 clamp(25px,2.3vw,34px)/1.06 Bricolage,sans-serif;letter-spacing:-.035em}.rw-blatt p{margin:12px 0 0}.rw-blatt .tv{display:block;margin-top:14px}
.rw-ton{padding:26px clamp(20px,2.2vw,32px) 28px;border-radius:24px;background:#fffaf4}.rw-phase{display:flex;align-items:center;gap:16px;min-height:52px}.rw-phase b{font:800 clamp(32px,3.2vw,46px)/1 Bricolage,sans-serif;letter-spacing:-.04em;color:#083f49;min-width:4.6em}.rw-phase span{display:flex;gap:7px}.rw-phase i{display:block;width:13px;height:13px;border-radius:50%;background:#083f49;opacity:.16}.rw-phase i.an{background:#ff8f66;opacity:1}.rw-ton .wahl{margin-top:22px}
.rw-buch{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));border-radius:14px;box-shadow:0 0 0 7px #083f49;perspective:1400px;margin:7px}.rw-seite{padding:26px clamp(18px,1.9vw,28px) 28px;background:#fffaf4;min-height:270px}.rw-links{border-radius:9px 0 0 9px;border-right:2px solid #083f4926;transform-origin:100% 50%}.rw-rechts{border-radius:0 9px 9px 0;background:repeating-linear-gradient(#fffaf4 0 31px,#083f4914 31px 32.500px)}.rw-blatt .rw-thema{margin:0 0 10px;font-weight:600;font-size:16px}.rw-blatt .rw-wer{margin-top:26px;font-weight:700}.rw-rechts p{margin-top:0;line-height:32.500px}.rw-zu{appearance:none;margin:22px 0 0;padding:10px 0;border:0;background:none;color:inherit;font:700 17px/1.2 Figtree,sans-serif;text-decoration:underline;text-underline-offset:.22em;cursor:pointer}
@media(max-width:1000px){.rw-zwei,.rw-breit .rw-platz{grid-template-columns:minmax(0,1fr)}.rw-zwei{gap:54px}}
@media(max-width:560px){.rw-kassette span{font-size:14px;padding-top:20px;padding-bottom:10px}.rw-fach{height:300px;padding-inline:8px;gap:8px}.rw-kassette{width:48px}.rw-frei{width:48px}.rw-buch{grid-template-columns:minmax(0,1fr)}.rw-seite{min-height:0}.rw-links{border-radius:9px 9px 0 0;border-right:0;border-bottom:2px solid #083f4926;transform-origin:50% 100%}.rw-rechts{border-radius:0 0 9px 9px}}
@media(max-width:340px){.rw-kassette{width:44px}.rw-fach ul{gap:3px}}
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
 const still=()=>{uhren.forEach(clearTimeout);uhren=[];if(rek)rek.classList.remove('rw-spielt');const k=rek&&rek.querySelector('.rw-kegel');if(k){k.style.transition='transform .6s';k.style.transform=''}if(ctx){laut.gain.cancelScheduledValues(ctx.currentTime);laut.gain.setValueAtTime(0,ctx.currentTime);ctx.suspend()}if(da&&ist&&!zu(da)){const b=blatt(da);b.querySelector('.rw-start').textContent='Nochmals hören';b.querySelector('.rw-phase').style.visibility='hidden'}};
 const spiel=()=>{still();klang();const b=blatt(da),T=TAKT[da.dataset.rw],p=b.querySelector('.rw-phase'),wort=p.firstElementChild,punkte=p.lastElementChild,kegel=rek.querySelector('.rw-kegel'),ende=performance.now()+4*60000;let i=0;p.style.visibility='';b.querySelector('.rw-start').textContent='Stopp';rek.classList.add('rw-spielt');
  const schritt=()=>{if(!feld.offsetHeight||performance.now()>ende)return still();const[was,s]=T[i++%T.length];wort.textContent=was;punkte.innerHTML='<i></i>'.repeat(s);atem(was,s);for(let n=0;n<s;n++)uhren.push(setTimeout(()=>punkte.children[n]&&punkte.children[n].classList.add('an'),n*1000));
   if(!ruhig&&was!=='Halten'){kegel.style.transition=`transform ${s}s cubic-bezier(.4,0,.5,1)`;kegel.style.transform=was==='Einatmen'?'scale(1.24)':'scale(.9)'}uhren=uhren.slice(-12);uhren.push(setTimeout(schritt,s*1000))};schritt()};
 const weg=()=>{if(!da)return;still();blatt(da).hidden=true;da.setAttribute('aria-expanded',false);if(rek)rek.classList.remove('rw-liegt');hin.hidden=false;da=null};
 const nimm=k=>{const gleich=da===k;weg();if(gleich)return;da=k;k.setAttribute('aria-expanded',true);hin.hidden=true;const b=blatt(k);b.hidden=false;
  if(zu(k)){b.querySelector('h4').innerHTML=k.querySelector('span').innerHTML;if(!ruhig&&b.animate)b.animate([{transform:'translateY(-30px)',opacity:0},{transform:'none',opacity:1}],{duration:300,easing:'ease-out'})}
  else if(ist){const t=k.querySelector('span').textContent.split(' '),m=t.length>2?Math.ceil(t.length*.6):t.length;rek.querySelector('.rw-zeile1').textContent=t.slice(0,m).join(' ');rek.querySelector('.rw-zeile2').textContent=t.slice(m).join(' ');rek.querySelector('.rw-huelle').setAttribute('fill',k.style.getPropertyValue('--f')==='#fffaf4'?'#7cc8c3':k.style.getPropertyValue('--f'));rek.classList.add('rw-liegt');
   if(!ruhig&&rek.animate)rek.querySelector('.rw-band').animate([{transform:'translateY(-110px)'},{transform:'translateY(5px)',offset:.75},{transform:'none'}],{duration:620,easing:'cubic-bezier(.3,.7,.4,1)'});
   klang();b.querySelector('.rw-phase').style.visibility='hidden';uhren.push(setTimeout(spiel,ruhig?0:700))}
  else if(!ruhig&&b.animate){const schmal=matchMedia('(max-width:560px)').matches;b.animate([{transform:'translateY(-46px)',opacity:0},{transform:'none',opacity:1}],{duration:320,easing:'ease-out'});b.querySelector('.rw-links').animate([{transform:schmal?'rotateX(-100deg)':'rotateY(100deg)'},{transform:'none'}],{duration:620,delay:160,fill:'backwards',easing:'cubic-bezier(.3,.8,.4,1)'})}
  feld.scrollIntoView({block:'nearest',behavior:ruhig?'instant':'smooth'})};
 knoepfe.forEach(k=>k.onclick=()=>nimm(k));addEventListener('zugangoffen',()=>{weg();knoepfe.forEach(k=>k.classList.remove('rw-gesperrt'))});alle('.rw-zurueck').forEach(z=>z.onclick=()=>{const k=da;weg();if(k)k.focus({preventScroll:true})});alle('.rw-start').forEach(s=>s.onclick=()=>rek.classList.contains('rw-spielt')?still():spiel());addEventListener('hashchange',()=>setTimeout(()=>{if(ist&&!feld.offsetHeight)still()},80))});
'''
