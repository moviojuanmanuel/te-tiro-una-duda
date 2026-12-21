import json, os, datetime
ROOT='/mnt/user-data/outputs/artifacts/84590b35-4dbb-4475-a49f-d081e943e183/project'
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Anton&amp;family=Bricolage+Grotesque:opsz,wdth,wght@12..96,75..100,200..800&amp;family=Inter:wght@400;600;800&amp;family=JetBrains+Mono:wght@500;700&amp;family=Unbounded:wght@400..900&amp;display=swap" rel="stylesheet">'
def page(title,w,h,body,bg):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<title>{title}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONTS}
<style>
body{{margin:0}}
a{{color:inherit}}
</style>
</helmet>
<div style="position: relative; width: {w}px; height: {h}px; overflow: hidden; background: {bg}; font-family: 'Inter', system-ui, sans-serif; box-sizing: border-box">
{body}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{
return {{}};
}}
}}
</script>
</body>
</html>
'''
# ---------- isotipos / ilustraciones (SVG inline) ----------
def iso_A(size, q='#FFE600', trail='#FFE600', bg=None):
    b=f'<rect width="200" height="200" rx="0" fill="{bg}"/>' if bg else ''
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" role="img" aria-label="Isotipo: signo de pregunta lanzado" style="display:block">{b}<path d="M14 186 Q46 112 92 150" fill="none" stroke="{trail}" stroke-width="7" stroke-linecap="round" stroke-dasharray="1 16"/><g transform="rotate(14 112 100)"><path d="M78 72 Q78 34 112 34 Q146 34 146 66 Q146 88 124 99 Q112 105 112 124 V132" fill="none" stroke="{q}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/><circle cx="112" cy="166" r="15" fill="{q}"/></g></svg>'
def iso_B(size, bub='#C6F432', q='#2340FF'):
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" role="img" aria-label="Isotipo: globo de diálogo con signo de pregunta" style="display:block"><path d="M40 22 H160 Q186 22 186 48 V122 Q186 148 160 148 H96 L52 184 L60 148 H40 Q14 148 14 122 V48 Q14 22 40 22 Z" fill="{bub}"/><path d="M78 66 Q78 42 100 42 Q124 42 124 62 Q124 76 110 83 Q100 88 100 102 V106" fill="none" stroke="{q}" stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/><circle cx="100" cy="128" r="10" fill="{q}"/></svg>'
def iso_C(size, bg='#FF5B1F', fg='#2A0F4F', r=36):
    return f'''<div role="img" aria-label="Isotipo: monograma TTUD" style="width:{size}px;height:{size}px;background:{bg};border-radius:{r*size/200:.0f}px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));align-items:center;justify-items:center;font-family:'Bricolage Grotesque';font-weight:800;font-variation-settings:'wdth' 75;color:{fg};font-size:{size*0.47:.0f}px;line-height:0.86;padding:{size*0.07:.0f}px;box-sizing:border-box;letter-spacing:-0.04em"><span>T</span><span>T</span><span>U</span><span style="color:#F6EBDD">D</span></div>'''
def earth(size, stroke, fill, land=None, sw=6):
    land = land or stroke
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" aria-hidden="true" style="display:block"><circle cx="100" cy="100" r="92" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/><path d="M52 58 q22 -14 40 2 q10 18 -6 30 q-14 10 -8 28 q-20 -2 -30 -22 q-6 -24 4 -38z M122 46 q26 6 34 30 q-14 6 -26 -2 q-12 6 -22 -6 q2 -14 14 -22z M118 116 q22 -8 34 10 q-4 26 -24 36 q-12 -10 -10 -46z" fill="{land}"/><ellipse cx="100" cy="100" rx="40" ry="92" fill="none" stroke="{stroke}" stroke-width="{sw*0.5}" opacity="0.55"/><path d="M8 100 H192" stroke="{stroke}" stroke-width="{sw*0.5}" opacity="0.55"/></svg>'
def pigeon(size, body, dark, eye='#FFFFFF'):
    return f'<svg viewBox="0 0 220 200" width="{size}" height="{size*200/220:.0f}" aria-hidden="true" style="display:block"><path d="M30 112 L4 92 L8 124 Z" fill="{dark}"/><ellipse cx="96" cy="118" rx="74" ry="50" fill="{body}"/><path d="M56 104 Q100 78 140 112 Q104 132 56 104 Z" fill="{dark}" opacity="0.55"/><circle cx="160" cy="70" r="30" fill="{body}"/><path d="M186 66 L212 74 L186 82 Z" fill="{dark}"/><circle cx="166" cy="64" r="6" fill="{eye}"/><circle cx="167" cy="64" r="3" fill="{dark}"/><path d="M84 166 V190 M110 166 V190 M76 190 H92 M102 190 H118" stroke="{dark}" stroke-width="6" stroke-linecap="round"/></svg>'
def clock(size, ring, hand, face):
    return f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" aria-hidden="true" style="display:block"><circle cx="100" cy="108" r="80" fill="{face}" stroke="{ring}" stroke-width="14"/><rect x="86" y="6" width="28" height="18" rx="4" fill="{ring}"/><path d="M100 108 L100 52" stroke="{hand}" stroke-width="12" stroke-linecap="round"/><path d="M100 108 L146 136" stroke="{hand}" stroke-width="12" stroke-linecap="round"/><path d="M100 108 L100 28 A80 80 0 0 1 176 132 Z" fill="{hand}" opacity="0.22"/></svg>'
ICONS={ # trazos 24x24
 'what':'<circle cx="11" cy="13" r="7"/><path d="M16 6 L21 3 M21 3 V8 M21 3 H16"/>',
 'curio':'<circle cx="10" cy="10" r="6"/><path d="M15 15 L21 21"/><path d="M8 9 Q10 6 12 9"/>',
 'hist':'<path d="M4 5 H11 V20 H4 Z M13 5 H20 V20 H13 Z"/><path d="M7 9 H9 M16 9 H18"/>',
 'mist':'<path d="M15 3 A9 9 0 1 0 21 15 A7 7 0 0 1 15 3 Z"/><circle cx="17" cy="8" r="0.6"/>'}
def icon(k,col,s=28,sw=2.2):
    return f'<svg viewBox="0 0 24 24" width="{s}" height="{s}" fill="none" stroke="{col}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="display:block;flex:none">{ICONS[k]}</svg>'
CATS=[('what','¿Qué pasaría si…?','40 %'),('curio','Curiosidades','30 %'),('hist','Historias sorprendentes','20 %'),('mist','Misterios','10 %')]

P={}
# ---------- A ----------
Y,N,W,G='#FFE600','#0B0B0B','#FFFFFF','#242424'
def logoA_stack(scale=1, c=Y, c2=W):
    s=scale
    return f'''<div style="display:flex;align-items:flex-end;gap:{8*s:.0f}px"><div style="display:flex;flex-direction:column;font-family:'Anton';text-transform:uppercase;line-height:0.86;letter-spacing:0.005em"><span style="font-size:{62*s:.0f}px;color:{c2}">Te tiro una</span><span style="font-size:{196*s:.0f}px;color:{c}">Duda</span></div><div style="margin-bottom:{18*s:.0f}px">{iso_A(140*s,q=c,trail=c2)}</div></div>'''
def logoA_line(scale=1,c=Y,c2=W):
    s=scale
    return f'''<div style="display:flex;align-items:center;gap:{10*s:.0f}px;font-family:'Anton';text-transform:uppercase;line-height:1;font-size:{64*s:.0f}px;white-space:nowrap"><span style="color:{c2}">Te tiro una</span><span style="color:{c}">duda</span>{iso_A(70*s,q=c,trail=c2)}</div>'''
P['A']=dict(key='A',name='Lanzada',bg=N,ink=W,acc=Y,soft=G,sub='#BDBDBD',
  concept='La pregunta como proyectil: el «?» sale disparado, deja su trayectoria punteada y aterriza en la palabra DUDA.',
  anim='El «?» entra desde la izquierda en parábola, rebota una vez sobre «DUDA» y queda inclinado. 0,6 s, con un «fiuu» + «pop».',
  sound='Silbido corto ascendente (lanzamiento) + pop seco al aterrizar · 0,5 s',
  pal=[('Amarillo eléctrico',Y,'principal'),('Negro tinta',N,'fondo'),('Blanco',W,'texto'),('Grafito',G,'superficies')],
  types=[("Anton","'Anton'",'400','Títulos, logo y subtítulos · OFL'),("Inter","'Inter'",'600/800','Textos y datos · OFL'),("JetBrains Mono","'JetBrains Mono'",'700','Cifras y etiquetas · OFL')],
  stack=logoA_stack, line=logoA_line, iso=lambda s: iso_A(s))
# ---------- B ----------
B_,L,BW,BN='#2340FF','#C6F432','#FFFFFF','#0A0F3D'
def logoB_stack(scale=1,c=BW,acc=L,on=B_):
    s=scale
    return f'''<div style="display:flex;flex-direction:column;align-items:flex-start;gap:{6*s:.0f}px;font-family:'Unbounded';font-weight:800;line-height:0.95;letter-spacing:-0.03em"><span style="font-size:{86*s:.0f}px;color:{c}">te tiro una</span><span style="position:relative;display:inline-flex;align-items:center;background:{acc};color:{on};font-size:{150*s:.0f}px;padding:{2*s:.0f}px {34*s:.0f}px {14*s:.0f}px;border-radius:{48*s:.0f}px">duda<svg viewBox="0 0 40 30" width="{58*s:.0f}" height="{44*s:.0f}" aria-hidden="true" style="position:absolute;left:{36*s:.0f}px;bottom:{-30*s:.0f}px"><path d="M0 0 H40 L6 30 Z" fill="{acc}"/></svg></span></div>'''
def logoB_line(scale=1,c=BW,acc=L,on=B_):
    s=scale
    return f'''<div style="display:flex;align-items:center;gap:{14*s:.0f}px;font-family:'Unbounded';font-weight:800;letter-spacing:-0.03em;font-size:{52*s:.0f}px;white-space:nowrap;color:{c}">{iso_B(78*s,bub=acc,q=on)}<span>te tiro una</span><span style="background:{acc};color:{on};padding:{2*s:.0f}px {18*s:.0f}px {8*s:.0f}px;border-radius:{26*s:.0f}px">duda</span></div>'''
P['B']=dict(key='B',name='Globo',bg=B_,ink=BW,acc=L,soft=BN,sub='#C9D1FF',
  concept='La duda como mensaje: un globo de chat que te escribe un amigo. Cercano, de internet, se lee como una notificación.',
  anim='Aparecen tres puntitos de «escribiendo…», el globo se infla con un rebote y adentro se dibuja el «?». 0,7 s.',
  sound='Burbuja de mensaje + «pop» corto al inflarse el globo · 0,4 s',
  pal=[('Azul eléctrico',B_,'principal'),('Verde lima',L,'acento'),('Blanco',BW,'texto'),('Azul noche',BN,'fondos oscuros')],
  types=[("Unbounded","'Unbounded'",'800','Títulos y logo · OFL'),("Inter","'Inter'",'600/800','Subtítulos y textos · OFL'),("JetBrains Mono","'JetBrains Mono'",'700','Cifras y etiquetas · OFL')],
  stack=logoB_stack, line=logoB_line, iso=lambda s: iso_B(s))
# ---------- C ----------
O,V,Cr,Li='#FF5B1F','#2A0F4F','#F6EBDD','#B79CFF'
def logoC_stack(scale=1,c=Cr,acc=O):
    s=scale
    return f'''<div style="display:flex;flex-direction:column;align-items:flex-start;font-family:'Bricolage Grotesque';font-weight:800;line-height:0.8;color:{c}"><span style="font-size:{56*s:.0f}px;letter-spacing:0.18em;font-variation-settings:'wdth' 100;padding-left:{6*s:.0f}px">TE TIRO UNA</span><span style="font-size:{250*s:.0f}px;font-variation-settings:'wdth' 75;letter-spacing:-0.07em;color:{acc};display:inline-block;transform:scaleY(1.18);transform-origin:top left;margin-top:{6*s:.0f}px">DUDA<span style="color:{c};letter-spacing:0">?</span></span></div>'''
def logoC_line(scale=1,c=Cr,acc=O):
    s=scale
    return f'''<div style="display:flex;align-items:center;gap:{18*s:.0f}px;font-family:'Bricolage Grotesque';font-weight:800;white-space:nowrap">{iso_C(96*s)}<span style="font-size:{40*s:.0f}px;letter-spacing:0.14em;color:{c}">TE TIRO UNA</span><span style="font-size:{92*s:.0f}px;font-variation-settings:'wdth' 75;letter-spacing:-0.06em;color:{acc};line-height:0.8">DUDA</span></div>'''
P['C']=dict(key='C',name='Encastre',bg=V,ink=Cr,acc=O,soft='#3B1C66',sub='#D9C8F5',
  concept='La duda deforma todo: letras estiradas y encastradas, y un monograma TTUD que funciona como sello. Editorial, de póster.',
  anim='DUDA cae desde arriba estirada, se aplasta al tocar la base (squash & stretch) y el «?» se encastra al final. 0,8 s.',
  sound='Golpe elástico grave (boing corto) + clic de encastre · 0,6 s',
  pal=[('Naranja intenso',O,'principal'),('Violeta profundo',V,'fondo'),('Crema',Cr,'texto'),('Lila',Li,'acento secundario')],
  types=[("Bricolage Grotesque","'Bricolage Grotesque'",'800 · ancho 75–100','Títulos y logo, se estira · OFL'),("Inter","'Inter'",'600/800','Subtítulos y textos · OFL'),("JetBrains Mono","'JetBrains Mono'",'700','Cifras y etiquetas · OFL')],
  stack=logoC_stack, line=logoC_line, iso=lambda s: iso_C(s))

def label(t,col,size=14):
    return f'<span style="font-family:\'JetBrains Mono\';font-weight:700;font-size:{size}px;letter-spacing:0.12em;text-transform:uppercase;color:{col}">{t}</span>'
def contrast_ok(h): # luminancia para decidir texto sobre muestra
    h=h.lstrip('#'); r,g,b=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return 0.2126*r+0.7152*g+0.0722*b
# ---------- tablero identidad ----------
def board_identidad(p):
    k=p['key']; bg,ink,acc,soft,sub=p['bg'],p['ink'],p['acc'],p['soft'],p['sub']
    sw=''.join(f'''<div style="display:flex;flex-direction:column;gap:10px;width:200px"><div style="height:130px;border-radius:14px;background:{h};border:2px solid {'#FFFFFF33' if h==bg else 'transparent'}"></div><span style="font-weight:800;font-size:18px;color:{ink}">{n}</span><span style="font-family:'JetBrains Mono';font-size:15px;color:{sub}">{h} · {r}</span></div>''' for n,h,r in p['pal'])
    ty=''.join(f'''<div style="display:flex;flex-direction:column;gap:6px;flex:1;min-width:0"><span style="font-family:{f};font-weight:{'400' if n=='Anton' else '800'};font-size:56px;line-height:1;color:{ink};{"font-variation-settings:'wdth' 75;" if 'Bricolage' in n else ''}">Aa ¿?</span><span style="font-weight:800;font-size:18px;color:{ink}">{n} {w}</span><span style="font-size:15px;color:{sub}">{u}</span></div>''' for n,f,w,u in p['types'])
    cats=''.join(f'''<div style="display:flex;align-items:center;gap:10px;padding:10px 16px 10px 12px;border-radius:999px;background:{soft};color:{ink}">{icon(ic,acc,26)}<span style="font-weight:800;font-size:16px">{t}</span><span style="font-family:'JetBrains Mono';font-size:14px;color:{sub}">{pc}</span></div>''' for ic,t,pc in CATS)
    mono_dark=p['stack'](0.42, c=ink, **({'c2':ink} if k=='A' else {'acc':ink,'on':bg} if k=='B' else {'acc':ink}))
    mono_light=p['stack'](0.42, c=bg if k!='A' else N, **({'c2':N} if k=='A' else {'acc':bg if k!='B' else BN,'on':'#FFFFFF'} if k=='B' else {'acc':V}))
    body=f'''
<div style="position:absolute;left:80px;top:64px;right:80px;display:flex;justify-content:space-between;align-items:baseline">{label(f'Propuesta {k} · {p["name"]}',acc,18)}{label('Te tiro una duda · identidad',sub,14)}</div>
<div style="position:absolute;left:80px;top:130px;width:980px;height:520px;border-radius:28px;background:{soft};display:flex;align-items:center;justify-content:center">{p['stack'](1.25)}</div>
<div style="position:absolute;left:1100px;top:130px;width:740px;display:flex;flex-direction:column;gap:18px">
{label('Concepto',acc)}
<p style="margin:0;font-size:26px;line-height:1.3;font-weight:600;color:{ink}">{p['concept']}</p>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-top:6px">
<div style="height:220px;border-radius:22px;background:{soft};display:flex;align-items:center;justify-content:center">{p['iso'](150)}</div>
<div style="height:220px;border-radius:22px;background:{soft};display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px">{label('Animación de logo',acc,13)}<p style="margin:0 22px;font-size:16px;line-height:1.35;color:{ink};text-align:center">{p['anim']}</p></div>
</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">
<div style="height:120px;border-radius:22px;background:{'#FFFFFF' if k!='A' else W};display:flex;align-items:center;justify-content:center;overflow:hidden">{mono_light}</div>
<div style="height:120px;border-radius:22px;background:{N if k!='C' else '#120626'};display:flex;align-items:center;justify-content:center;overflow:hidden">{mono_dark}</div>
</div>
<div style="display:flex;gap:10px;align-items:center">{label('Firma sonora',acc,13)}<span style="font-size:16px;color:{sub}">{p['sound']}</span></div>
</div>
<div style="position:absolute;left:80px;top:690px;display:flex;gap:20px">{sw}</div>
<div style="position:absolute;left:980px;top:690px;width:860px;display:flex;gap:28px">{ty}</div>
<div style="position:absolute;left:80px;top:960px;right:80px;display:flex;gap:12px;flex-wrap:wrap;align-items:center">{label('Categorías',acc,13)}{cats}</div>
<div style="position:absolute;left:80px;top:906px;width:880px;height:2px;background:{soft}"></div>'''
    return page(f'Propuesta {k} — identidad',1920,1080,body,bg)
# ---------- tablero redes ----------
def board_redes(p):
    k=p['key']; bg,ink,acc,soft,sub=p['bg'],p['ink'],p['acc'],p['soft'],p['sub']
    bw,bh=1280,720; sw,sh=bw*1546/2560,bh*423/1440; sx,sy=(bw-sw)/2,(bh-sh)/2
    deco={'A':f'<div style="position:absolute;left:-60px;top:-40px;opacity:0.18">{iso_A(420,q=Y,trail=W)}</div><div style="position:absolute;right:-30px;bottom:-60px;opacity:0.9">{iso_A(330,q=Y,trail=W)}</div>',
          'B':f'<div style="position:absolute;left:60px;top:40px;width:220px;height:110px;border-radius:55px;background:{BN};opacity:0.5"></div><div style="position:absolute;right:70px;bottom:50px;width:300px;height:140px;border-radius:70px;background:{L}"></div><div style="position:absolute;right:120px;top:60px">{iso_B(180,bub=W,q=B_)}</div>',
          'C':f'<div style="position:absolute;left:-40px;bottom:-120px;font-family:\'Bricolage Grotesque\';font-weight:800;font-size:520px;line-height:0.8;color:{O};opacity:0.9;font-variation-settings:\'wdth\' 75;letter-spacing:-0.06em">¿?</div><div style="position:absolute;right:60px;top:60px">{iso_C(170)}</div>'}[k]
    banner=f'''<div style="position:absolute;left:80px;top:150px;width:{bw}px;height:{bh}px;border-radius:24px;overflow:hidden;background:{bg if k!='A' else N};border:2px solid {soft}">{deco}
<div style="position:absolute;left:{sx:.0f}px;top:{sy:.0f}px;width:{sw:.0f}px;height:{sh:.0f}px;border:2px dashed {ink}88;border-radius:10px;display:flex;align-items:center;justify-content:center;box-sizing:border-box">{p['line'](0.78)}</div>
<div style="position:absolute;left:{sx:.0f}px;top:{sy+sh+14:.0f}px">{label('Nuevas dudas todos los días',ink,14)}</div></div>'''
    av=lambda s: f'<div style="width:{s}px;height:{s}px;border-radius:50%;overflow:hidden;background:{acc};display:flex;align-items:center;justify-content:center;flex:none">{iso_A(s*0.78,q=N,trail=N) if k=="A" else iso_B(s*0.78,bub=W,q=B_) if k=="B" else iso_C(s*0.72,r=0)}</div>'
    if k=='B': av=lambda s: f'<div style="width:{s}px;height:{s}px;border-radius:50%;overflow:hidden;background:{B_};border:{max(2,s*0.03):.0f}px solid {L};box-sizing:border-box;display:flex;align-items:center;justify-content:center;flex:none">{iso_B(s*0.72,bub=L,q=B_)}</div>'
    wm=f'<div style="position:relative;width:260px;height:462px;border-radius:22px;overflow:hidden;background:#3a3f4a"><div style="position:absolute;inset:0;background:repeating-linear-gradient(135deg,#454b57 0 24px,#3a3f4a 24px 48px)"></div><div style="position:absolute;right:14px;top:16px;opacity:0.85">{p["iso"](44)}</div><span style="position:absolute;left:16px;bottom:16px;color:#fff;font-size:13px;font-weight:600">Marca de agua · arriba a la derecha</span></div>'
    body=f'''
<div style="position:absolute;left:80px;top:64px;right:80px;display:flex;justify-content:space-between;align-items:baseline">{label(f'Propuesta {k} · {p["name"]} · redes',acc,18)}{label('Banner YouTube 2560 × 1440 (al 50 %) · zona segura punteada 1546 × 423',sub,13)}</div>
{banner}
<div style="position:absolute;left:1420px;top:150px;width:420px;display:flex;flex-direction:column;gap:28px">
{label('Foto de perfil',acc)}
<div style="display:flex;align-items:flex-end;gap:22px">{av(220)}{av(96)}{av(44)}</div>
<div style="display:flex;align-items:center;gap:14px;padding:16px;border-radius:18px;background:{soft}">{av(56)}<div style="display:flex;flex-direction:column;gap:2px"><span style="font-weight:800;font-size:19px;color:{ink}">Te tiro una duda</span><span style="font-size:14px;color:{sub}">@tetirounaduda · [SUSCRIPTORES]</span></div></div>
{label('Marca de agua',acc)}
{wm}
</div>'''
    return page(f'Propuesta {k} — redes',1920,1080,body,bg)
# ---------- miniaturas ----------
def board_minis(p):
    k=p['key']; bg,ink,acc,soft,sub=p['bg'],p['ink'],p['acc'],p['soft'],p['sub']
    if k=='A':
        t1=f'''<div style="position:absolute;inset:0;background:{N}"></div><div style="position:absolute;right:50px;top:110px">{earth(500,Y,N,Y,7)}</div>
<div style="position:absolute;left:64px;top:70px;font-family:'Anton';text-transform:uppercase;line-height:0.92;color:{W};font-size:110px;width:680px">Si la Tierra frena<br><span style="color:{Y};font-size:250px;line-height:0.9">1 seg</span></div>
<div style="position:absolute;left:64px;bottom:56px;background:{Y};color:{N};font-family:'Anton';font-size:44px;padding:6px 18px;transform:rotate(-3deg);text-transform:uppercase">¿Qué pasaría?</div>'''
        t2=f'''<div style="position:absolute;inset:0;background:{Y}"></div><div style="position:absolute;right:60px;top:120px">{clock(450,N,N,Y)}</div>
<div style="position:absolute;left:64px;top:70px;font-family:'Anton';text-transform:uppercase;line-height:0.94;color:{N}"><span style="font-size:104px">La guerra<br>más corta</span><br><span style="font-size:220px">38 min</span></div>
<div style="position:absolute;left:66px;bottom:52px;font-family:'JetBrains Mono';font-weight:700;font-size:30px;color:{N}">ZANZÍBAR · 1896</div>'''
    elif k=='B':
        t1=f'''<div style="position:absolute;inset:0;background:{B_}"></div><div style="position:absolute;right:70px;top:90px">{earth(540,W,B_,L,7)}</div>
<div style="position:absolute;left:64px;top:84px;width:600px;font-family:'Unbounded';font-weight:800;font-size:86px;line-height:0.98;letter-spacing:-0.03em;color:{W}">¿y si la tierra frena</div>
<div style="position:absolute;left:64px;top:440px;background:{L};color:{B_};font-family:'Unbounded';font-weight:800;font-size:150px;line-height:1;padding:10px 40px 26px;border-radius:60px;letter-spacing:-0.04em">1 seg?</div>'''
        t2=f'''<div style="position:absolute;inset:0;background:{BN}"></div><div style="position:absolute;right:80px;top:110px">{clock(480,L,W,BN)}</div>
<div style="position:absolute;left:64px;top:84px;width:640px;font-family:'Unbounded';font-weight:800;font-size:80px;line-height:1;letter-spacing:-0.03em;color:{W}">la guerra más corta duró</div>
<div style="position:absolute;left:64px;top:430px;background:{L};color:{BN};font-family:'Unbounded';font-weight:800;font-size:150px;line-height:1;padding:10px 40px 26px;border-radius:60px;letter-spacing:-0.04em">38 min</div>'''
    else:
        t1=f'''<div style="position:absolute;inset:0;background:{V}"></div><div style="position:absolute;right:50px;top:120px">{earth(520,Cr,O,Cr,7)}</div>
<div style="position:absolute;left:60px;top:40px;font-family:'Bricolage Grotesque';font-weight:800;line-height:0.8;color:{Cr}"><span style="font-size:70px;letter-spacing:0.1em">SI LA TIERRA FRENA</span><br><span style="display:inline-block;font-size:430px;font-variation-settings:'wdth' 75;letter-spacing:-0.07em;color:{O};transform:scaleY(1.12);transform-origin:top left">1s</span></div>'''
        t2=f'''<div style="position:absolute;inset:0;background:{O}"></div><div style="position:absolute;right:70px;top:110px">{clock(500,V,V,Cr)}</div>
<div style="position:absolute;left:60px;top:50px;font-family:'Bricolage Grotesque';font-weight:800;line-height:0.8;color:{V}"><span style="font-size:64px;letter-spacing:0.1em">LA GUERRA MÁS CORTA</span><br><span style="display:inline-block;font-size:360px;font-variation-settings:'wdth' 75;letter-spacing:-0.07em;transform:scaleY(1.12);transform-origin:top left">38'</span></div>
<div style="position:absolute;left:66px;bottom:50px;background:{V};color:{Cr};font-family:'JetBrains Mono';font-weight:700;font-size:28px;padding:8px 16px">ZANZÍBAR · 1896</div>'''
    corner=f'<div style="position:absolute;right:22px;bottom:22px;opacity:0.9">{p["iso"](70)}</div>'
    body=f'''
<div style="position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden">{t1}{corner}</div>
<div style="position:absolute;left:0;top:800px;width:1280px;height:720px;overflow:hidden">{t2}{corner}</div>'''
    return page(f'Propuesta {k} — miniaturas',1280,1520,body,'#111111')
# ---------- Shorts ----------
def board_shorts(p):
    k=p['key']; bg,ink,acc,soft,sub=p['bg'],p['ink'],p['acc'],p['soft'],p['sub']
    def sub_line(words, hi):
        if k=='A':
            return ' '.join(f'<span style="{"background:"+Y+";color:"+N+";padding:0 12px;display:inline-block;transform:rotate(-3deg)" if w==hi else "color:#FFFFFF;-webkit-text-stroke:10px #0B0B0B;paint-order:stroke fill"}">{w}</span>' for w in words.split())
        if k=='B':
            return ' '.join(f'<span style="{"background:"+L+";color:"+B_+";border-radius:16px;padding:0 12px" if w==hi else ""}">{w}</span>' for w in words.split())
        return ' '.join(f'<span style="{"color:"+O if w==hi else ""}">{w}</span>' for w in words.split())
    def subs(words,hi,top):
        if k=='A': st=f"font-family:'Anton';font-size:96px;line-height:1.05;text-transform:uppercase;text-align:center"
        elif k=='B': st=f"font-family:'Inter';font-weight:800;font-size:74px;line-height:1.15;color:{BN};text-align:center;background:#FFFFFF;border-radius:44px;padding:22px 34px"
        else: st=f"font-family:'Inter';font-weight:800;font-size:76px;line-height:1.1;color:{Cr};text-align:center;background:{V};padding:16px 28px"
        return f'<div style="position:absolute;left:110px;right:170px;top:{top-230}px;display:flex;justify-content:center"><div style="{st}">{sub_line(words,hi)}</div></div>'
    ui=f'''<div style="position:absolute;right:28px;top:1000px;display:flex;flex-direction:column;gap:34px;align-items:center;opacity:0.55">{''.join('<div style="width:76px;height:76px;border-radius:50%;background:#FFFFFF"></div>' for _ in range(4))}</div>
<div style="position:absolute;left:0;right:0;top:0;height:220px;border-bottom:3px dashed #FF2D55AA;box-sizing:border-box"></div><div style="position:absolute;left:0;right:0;bottom:0;height:420px;border-top:3px dashed #FF2D55AA;box-sizing:border-box"></div>
<span style="position:absolute;left:20px;bottom:384px;font-family:'JetBrains Mono';font-size:22px;color:#FF2D55">zona de interfaz · sin subtítulos acá</span>'''
    if k=='A':
        f1bg=N; f1=f'''<div style="position:absolute;left:0;right:0;top:470px;display:flex;justify-content:center">{earth(560,Y,N,Y,6)}</div>
<div style="position:absolute;left:90px;top:300px">{iso_A(220)}</div>
<div style="position:absolute;left:0;right:0;top:250px;display:flex;justify-content:center"><div style="background:{Y};color:{N};font-family:'Anton';font-size:84px;text-transform:uppercase;padding:6px 26px;transform:rotate(-3deg)">Te tiro una duda…</div></div>
{subs('¿Y si la Tierra frena UN SEGUNDO?','SEGUNDO?',1340)}'''
        f2bg=Y; f2=f'''<div style="position:absolute;left:0;right:0;top:420px;display:flex;justify-content:center">{pigeon(620,N,'#3a3a3a',Y)}</div>
<div style="position:absolute;left:80px;top:270px;font-family:'Anton';font-size:64px;color:{N};text-transform:uppercase">0:14 · Revelación</div>
{subs('Se quedan en el nido hasta ser casi ADULTAS','ADULTAS',1300)}'''
    elif k=='B':
        f1bg=B_; f1=f'''<div style="position:absolute;left:0;right:0;top:480px;display:flex;justify-content:center">{earth(540,W,B_,L,6)}</div>
<div style="position:absolute;left:110px;top:270px;display:flex;align-items:center;gap:20px">{iso_B(150,bub=L,q=B_)}<div style="background:#FFFFFF;color:{BN};font-family:'Unbounded';font-weight:800;font-size:58px;padding:20px 32px;border-radius:40px 40px 40px 8px">te tiro una duda…</div></div>
{subs('¿y si la Tierra frena un segundo?','segundo?',1340)}'''
        f2bg=BN; f2=f'''<div style="position:absolute;left:0;right:0;top:430px;display:flex;justify-content:center">{pigeon(620,W,B_,L)}</div>
<div style="position:absolute;left:110px;top:280px;background:{L};color:{BN};font-family:'Unbounded';font-weight:800;font-size:46px;padding:14px 26px;border-radius:30px">dato que nadie te contó</div>
{subs('se quedan en el nido hasta ser casi adultas','adultas',1290)}'''
    else:
        f1bg=V; f1=f'''<div style="position:absolute;left:-60px;right:-60px;top:560px;display:flex;justify-content:center">{earth(480,Cr,O,Cr,6)}</div>
<div style="position:absolute;left:80px;top:250px;font-family:'Bricolage Grotesque';font-weight:800;line-height:0.82;color:{Cr}"><span style="font-size:60px;letter-spacing:0.12em">TE TIRO UNA</span><br><span style="display:inline-block;font-size:250px;font-variation-settings:'wdth' 75;letter-spacing:-0.07em;color:{O};transform:scaleY(1.15);transform-origin:top left">DUDA…</span></div>
{subs('¿y si la Tierra frena un segundo?','segundo?',1340)}'''
        f2bg=O; f2=f'''<div style="position:absolute;left:0;right:0;top:450px;display:flex;justify-content:center">{pigeon(620,V,'#14062a',Cr)}</div>
<div style="position:absolute;left:80px;top:270px;background:{V};color:{Cr};font-family:'JetBrains Mono';font-weight:700;font-size:40px;padding:12px 20px">00:14 · LA REVELACIÓN</div>
{subs('se quedan en el nido hasta ser casi adultas','adultas',1300)}'''
    wm=f'<div style="position:absolute;right:40px;top:240px;opacity:0.8">{p["iso"](70)}</div>'
    body=f'''
<div style="position:absolute;left:0;top:0;width:1080px;height:1920px;overflow:hidden;background:{f1bg}">{f1}{ui}</div>
<div style="position:absolute;left:1160px;top:0;width:1080px;height:1920px;overflow:hidden;background:{f2bg}">{f2}{wm}{ui}</div>'''
    return page(f'Propuesta {k} — fotogramas de Shorts',2240,1920,body,'#111111')
# ---------- Main ----------
def board_main():
    cols=''
    for k in 'ABC':
        p=P[k]
        chips=''.join(f'<div style="flex:1;height:54px;background:{h};{"border:2px solid #ffffff33;" if h==p["bg"] else ""}"></div>' for n,h,r in p['pal'])
        cols+=f'''<div style="flex:1;min-width:0;border-radius:28px;overflow:hidden;background:{p['bg']};display:flex;flex-direction:column">
<div style="height:470px;display:flex;align-items:center;justify-content:center;overflow:hidden">{p['stack'](0.62)}</div>
<div style="display:flex">{chips}</div>
<div style="padding:28px 32px 34px;display:flex;flex-direction:column;gap:10px"><div style="display:flex;align-items:center;gap:12px">{label(f'Propuesta {k} · {p["name"]}',p['acc'],16)}{'<span style="font-family:JetBrains Mono;font-weight:700;font-size:14px;letter-spacing:0.12em;background:#C6F432;color:#0A0F3D;padding:6px 12px;border-radius:999px">ELEGIDA</span>' if k=='B' else ''}</div><p style="margin:0;font-size:20px;line-height:1.4;color:{p['ink']}">{p['concept']}</p></div></div>'''
    body=f'''<div style="position:absolute;inset:0;padding:72px 80px;box-sizing:border-box;display:flex;flex-direction:column;gap:36px">
<div style="display:flex;justify-content:space-between;align-items:flex-end"><h1 style="margin:0;font-family:'Anton';font-weight:400;font-size:84px;line-height:0.9;color:#FFFFFF;text-transform:uppercase">Te tiro una duda<br><span style="color:#8C8C8C;font-size:44px">Tres direcciones de marca</span></h1>{label('Etapa 1 · identidad visual · 16/12/2026',"#8C8C8C",14)}</div>
<div style="display:flex;gap:28px;flex:1;min-height:0">{cols}</div></div>'''
    return page('Te tiro una duda — tres direcciones',1920,1080,body,'#111111')

files={'Main.dc.html':board_main()}
for k in 'ABC':
    files[f'{k}-identidad.dc.html']=board_identidad(P[k]); files[f'{k}-redes.dc.html']=board_redes(P[k]); files[f'{k}-miniaturas.dc.html']=board_minis(P[k]); files[f'{k}-shorts.dc.html']=board_shorts(P[k])
for n,c in files.items(): open(f'{ROOT}/{n}','w').write(c)
# canvas
boards={'Main.dc.html':{'x':0,'y':0,'w':1920,'h':1080,'title':'Tres direcciones'}}
notes={}
order=['Main.dc.html']
for i,k in enumerate('ABC'):
    y=1400+i*(1920+420)
    nm=P[k]['name']
    boards[f'{k}-identidad.dc.html']={'x':0,'y':y,'w':1920,'h':1080,'title':f'{k} · {nm} · identidad'}
    boards[f'{k}-redes.dc.html']={'x':2000,'y':y,'w':1920,'h':1080,'title':f'{k} · {nm} · redes'}
    boards[f'{k}-miniaturas.dc.html']={'x':4000,'y':y,'w':1280,'h':1520,'title':f'{k} · {nm} · miniaturas'}
    boards[f'{k}-shorts.dc.html']={'x':5360,'y':y,'w':2240,'h':1920,'title':f'{k} · {nm} · fotogramas de Shorts'}
    order+= [f'{k}-identidad.dc.html',f'{k}-redes.dc.html',f'{k}-miniaturas.dc.html',f'{k}-shorts.dc.html']
    notes[f'titulo{k}']={'x':0,'y':y-260,'text':f'Propuesta {k} · {nm}','kind':'title1','maxW':7600}
canvas={'v':3,'createdOnFiles':{'v':1,'at':datetime.datetime.utcnow().strftime('%Y-%m-%dT%H:%M:%SZ')},'title':'TE TIRO UNA DUDA — propuestas de marca','launch':{'view':'canvas'},'pages':[],'boards':boards,'order':order,'notes':notes,'designSystems':[]}
open(f'{ROOT}/canvas.json','w').write(json.dumps(canvas,ensure_ascii=False,indent=2))
print({n:len(c) for n,c in files.items()})
