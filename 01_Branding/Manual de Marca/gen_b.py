# Tableros de la dirección elegida (B · Globo): manual y motion. Corre gen.py primero.
exec(open('/home/claude/ttudgen/gen.py').read())
import re
LOG='/home/claude/ttudgen/logos'
def svgf(name,h=None,w=None,uid=''):
    t=open(f'{LOG}/{name}').read()
    t=t.replace('id="k"',f'id="k{uid}"').replace('url(#k)',f'url(#k{uid})')
    t=re.sub(r'<title>.*?</title>','',t)
    t=re.sub(r' width="[\d.]+" height="[\d.]+"', f' style="display:block;{"height:%dpx;"%h if h else ""}{"width:%dpx;"%w if w else ""}max-width:100%"',t,count=1)
    return t
SUB='#C9D1FF'
def tile(inner,bg,cap,capcol,h=230):
    return f'<div style="display:flex;flex-direction:column;gap:8px;min-width:0"><div style="height:{h}px;border-radius:20px;background:{bg};display:flex;align-items:center;justify-content:center;padding:18px;box-sizing:border-box;overflow:hidden">{inner}</div><span style="font-size:15px;color:{capcol}">{cap}</span></div>'
def board_manual():
    tiles=[tile(svgf('ttud-logo-principal-color-transparente.svg',h=170),B_,'Principal · color sobre azul',SUB),
           tile(svgf('ttud-logo-principal-positivo.svg',h=170),'#FFFFFF','Principal · positivo (fondos claros)',SUB),
           tile(svgf('ttud-logo-principal-mono-blanco.svg',h=170,uid='w'),'#151D63','Mono blanco · «duda» calada',SUB),
           tile(svgf('ttud-logo-principal-mono-negro.svg',h=170,uid='n'),'#FFFFFF','Mono negro · «duda» calada',SUB)]
    row2=[tile(svgf('ttud-logo-horizontal-positivo.svg',w=560),'#FFFFFF','Horizontal · cabeceras y créditos',SUB,150),
          tile(svgf('ttud-isotipo-color.svg',h=110),'#151D63','Isotipo · marca de agua y favicon',SUB,150),
          tile(svgf('ttud-foto-de-perfil.svg',h=120),'#151D63','Foto de perfil',SUB,150)]
    prop=[('Azul eléctrico',B_,60),('Blanco',BW,20),('Verde lima',L,12),('Azul noche',BN,8)]
    bar=''.join(f'<div style="flex:{p};background:{h};display:flex;align-items:flex-end;padding:10px 12px;box-sizing:border-box;{"border:2px solid #ffffff44;" if h==BN else ""}"><span style="font-family:JetBrains Mono;font-weight:700;font-size:15px;color:{BN if h in (BW,L) else BW}">{p} %</span></div>' for n,h,p in prop)
    names=''.join(f'<div style="display:flex;align-items:center;gap:8px;font-size:15px;color:{SUB}"><span style="width:14px;height:14px;border-radius:4px;background:{h};border:1px solid #ffffff55;flex:none"></span>{n} · {h}</div>' for n,h,p in prop)
    hier=[("'Unbounded'",'800','96–140 px','Títulos y ganchos en Shorts',"¿y si…?"),
          ("'Inter'",'800','64–76 px','Subtítulos, en globo blanco',"casi adultas"),
          ("'JetBrains Mono'",'700','40–90 px','Cifras, fechas y contadores',"1.670 km/h")]
    hrows=''.join(f'<div style="display:flex;align-items:baseline;gap:18px;padding:12px 0;border-bottom:1px solid #ffffff22"><span style="font-family:{f};font-weight:{w};font-size:34px;color:{BW};flex:1;min-width:0;white-space:nowrap;overflow:hidden">{ex}</span><span style="font-size:15px;color:{SUB};width:260px;flex:none">{u} · {px}</span></div>' for f,w,px,u,ex in hier)
    rules=[('Sí','El globo lima siempre lleva «duda» en azul. Es la firma.'),
           ('Sí','Dejá alrededor del logo un aire igual a la mitad del alto del globo.'),
           ('Sí','Tamaño mínimo: logo principal 120 px de ancho; isotipo 24 px.'),
           ('No','No cambies los colores del globo ni lo pongas sobre fotos sin una placa azul.'),
           ('No','No deformes, rotes ni le agregues sombras o degradés al logo.'),
           ('No','No escribas «duda» fuera del globo en piezas de marca.')]
    rr=''.join(f'<div style="display:flex;gap:12px;align-items:flex-start"><span style="flex:none;font-family:JetBrains Mono;font-weight:700;font-size:13px;padding:4px 10px;border-radius:999px;background:{L if a=="Sí" else "#FF5A7A"};color:{BN}">{a.upper()}</span><span style="font-size:17px;line-height:1.35;color:{BW}">{t}</span></div>' for a,t in rules)
    body=f'''
<div style="position:absolute;left:80px;top:60px;right:80px;display:flex;justify-content:space-between;align-items:baseline">{label('Dirección elegida · B Globo · manual de marca v1',L,18)}{label('Te tiro una duda',SUB,14)}</div>
<div style="position:absolute;left:80px;top:120px;width:1100px;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px">{''.join(tiles)}</div>
<div style="position:absolute;left:80px;top:690px;width:1100px;display:grid;grid-template-columns:2fr 1fr 1fr;gap:18px">{''.join(row2)}</div>
<div style="position:absolute;left:1240px;top:120px;width:600px;display:flex;flex-direction:column;gap:12px">
{label('Proporción de color en pantalla',L,13)}
<div style="display:flex;height:120px;border-radius:16px;overflow:hidden">{bar}</div>
<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:6px 16px">{names}</div>
<div style="height:18px"></div>{label('Jerarquía tipográfica en video',L,13)}
<div>{hrows}</div>
<div style="height:18px"></div>{label('Reglas',L,13)}
<div style="display:flex;flex-direction:column;gap:12px">{rr}</div></div>'''
    return page('B Globo — manual de marca',1920,1080,body,BN)
# ----- motion -----
def mini(bg,inner,cap_t,cap_cam,cap_mov,cap_sfx,n):
    bg='#16206E' if bg==BN else bg
    fr=f'<div style="width:1080px;height:1920px;position:relative;overflow:hidden;background:{bg};transform:scale(0.25);transform-origin:top left">{inner}</div>'
    return f'''<div style="width:270px;flex:none;display:flex;flex-direction:column;gap:10px"><div style="width:270px;height:480px;border-radius:18px;overflow:hidden;position:relative">{fr}<span style="position:absolute;left:10px;top:10px;font-family:JetBrains Mono;font-weight:700;font-size:13px;background:{L};color:{BN};padding:3px 8px;border-radius:999px">{n} · {cap_t}</span></div>
<div style="display:flex;flex-direction:column;gap:6px;font-size:14px;line-height:1.35;color:{BW}"><span><b style="color:{L}">Cámara</b> · {cap_cam}</span><span><b style="color:{L}">Se mueve</b> · {cap_mov}</span><span><b style="color:{L}">Sonido</b> · {cap_sfx}</span></div></div>'''
def dots(col,op=0.18,gap=60):
    return f'<div style="position:absolute;inset:-60px;background-image:radial-gradient({col} 6px, transparent 7px);background-size:{gap}px {gap}px;opacity:{op}"></div>'
def bubble(txt,size=58,bg=BW,fg=BN,r='40px 40px 40px 8px'):
    return f'<div style="background:{bg};color:{fg};font-family:Unbounded;font-weight:800;font-size:{size}px;padding:22px 34px;border-radius:{r};line-height:1.15">{txt}</div>'
def arrow_tag(t,x,y):
    return f'<div style="position:absolute;left:{x}px;top:{y}px;font-family:JetBrains Mono;font-weight:700;font-size:44px;color:{L};border:4px dashed {L};padding:10px 18px;border-radius:20px">{t}</div>'
def speed(col):
    return ''.join(f'<div style="position:absolute;left:{(i*137)%900}px;top:{200+i*150}px;width:{220+(i*53)%260}px;height:14px;border-radius:7px;background:{col};opacity:0.35"></div>' for i in range(10))
def board_motion():
    f=[]
    f.append(mini(B_,dots(BW)+f'''<div style="position:absolute;left:110px;top:560px;display:flex;align-items:center;gap:24px">{iso_B(170,bub=L,q=B_)}{bubble('<span style="letter-spacing:0.2em">• • •</span>',70)}</div>
<div style="position:absolute;left:110px;top:820px">{bubble('te tiro una duda…',64)}</div>{arrow_tag('PUSH-IN ↘',560,1240)}''',
      '0:00','acercamiento lento al globo','puntitos «escribiendo…», el globo se infla con rebote; fondo de puntos que deriva','burbuja de mensaje + pop',1))
    f.append(mini(B_,dots(BW)+f'''<div style="position:absolute;left:0;right:0;top:820px;display:flex;justify-content:center">{earth(620,BW,B_,L,6)}</div>
<div style="position:absolute;left:90px;right:90px;top:280px;font-family:Unbounded;font-weight:800;font-size:96px;line-height:1.25;color:{BW}">¿y si la Tierra frena <span style="display:inline-block;background:{L};color:{B_};border-radius:22px;padding:0 18px 6px;line-height:1.1">un seg</span><span style="display:inline-block;width:10px;height:96px;background:{L};vertical-align:-10px;margin-left:8px"></span></div>{arrow_tag('ZOOM AL CURSOR',90,1560)}''',
      '0:02','zoom que sigue al texto mientras se escribe','letras de a una; la Tierra entra girando desde abajo','tecleo suave + whoosh',2))
    f.append(mini(BN,f'''<div style="position:absolute;left:140px;top:430px;width:800px;height:800px;border-radius:50%;border:16px solid {BW};overflow:hidden;background:linear-gradient(135deg,#1B2C9E,#2340FF);display:flex;align-items:center;justify-content:center;box-sizing:border-box"><span style="font-family:JetBrains Mono;font-weight:700;font-size:40px;color:{BW};text-align:center;padding:40px">CLIP REAL<br>la Tierra desde el espacio<br>(Pixabay / NASA)<br>en duotono azul</span></div>
<div style="position:absolute;left:90px;top:1300px">{bubble('<span style="font-family:JetBrains Mono">~1.670 km/h</span> en el ecuador',54,L,BN,'40px')}</div>''',
      '0:05','paralaje: el clip va más lento que el texto','video real recortado como sticker con borde blanco; la cifra cuenta de 0 a 1.670','ambiente espacial grave',3))
    f.append(mini(B_,speed(BW)+f'''<div style="position:absolute;left:0;right:0;top:700px;display:flex;justify-content:center;transform:rotate(-8deg)">{earth(560,BW,B_,L,6)}</div>
<div style="position:absolute;left:600px;top:560px;transform:rotate(24deg)">{pigeon(300,BW,BN,L)}</div>
<div style="position:absolute;left:90px;top:300px">{bubble('¡todo sale volando!',66,L,BN,'40px')}</div>{arrow_tag('SHAKE + ZOOM OUT',110,1460)}''',
      '0:12','sacudón y alejamiento rápido','lo que no está atado sale despedido con líneas de velocidad','golpe grave + viento',4))
    f.append(mini(BN,dots(L,0.12)+f'''<div style="position:absolute;left:110px;top:420px;display:flex;align-items:flex-end;gap:40px;height:700px">{''.join(f'<div style="width:150px;height:{h}px;border-radius:24px 24px 0 0;background:{c}"></div>' for h,c in [(220,SUB),(420,BW),(680,L),(360,BW)])}</div>
<div style="position:absolute;left:110px;top:1200px;font-family:JetBrains Mono;font-weight:700;font-size:120px;color:{L}">00:00:01</div>{arrow_tag('PANEO →',600,280)}''',
      '0:20','paneo lateral por los datos','las barras crecen, el contador corre; fondo de puntos lima','tics de conteo',5))
    f.append(mini(B_,dots(BW)+f'''<div style="position:absolute;left:110px;top:420px">{bubble('Ahora te toca a vos.',62)}</div>
<div style="position:absolute;left:180px;top:640px">{bubble('Tirame una duda',62,L,BN,'40px 40px 8px 40px')}</div>
<div style="position:absolute;left:110px;top:960px;display:flex;gap:20px;align-items:center"><div style="width:90px;height:90px;border-radius:50%;background:{SUB}"></div>{bubble('¿y si la Luna desaparece?',44,BN,BW,'30px')}</div>{arrow_tag('PULL-BACK AL LOGO',110,1500)}''',
      '0:30','alejamiento final que revela el logo','entra un comentario de ejemplo; el globo del logo se infla','notificación + pop de firma',6))
    rules=['Todo lo que está en pantalla se anima: si hay un pájaro, el pájaro se mueve; si está la Tierra, gira.',
           'El texto también se anima: se escribe, rebota, cambia de tamaño con el dato.',
           'Nunca queda espacio quieto: si arriba o abajo está vacío, el fondo se mueve (puntos, líneas, formas).',
           'Cámara viva: acercamientos al texto mientras se escribe y a los elementos según lo que se cuenta.',
           'Mezcla: ilustración plana para animales y objetos + clips o fotos reales de fondo para lo concreto.',
           'Sonidos, videos y fotos de bancos gratuitos (Pixabay y similares), que suenen naturales, con licencia anotada.',
           'Cada video tiene su propio guion y su tiempo de trabajo. Nada de plantilla repetida.']
    rl=''.join(f'<div style="display:flex;gap:14px;align-items:flex-start"><span style="flex:none;width:34px;height:34px;border-radius:50%;background:{L};color:{BN};font-family:JetBrains Mono;font-weight:700;font-size:16px;display:flex;align-items:center;justify-content:center">{i+1}</span><span style="font-size:19px;line-height:1.35;color:{BW}">{t}</span></div>' for i,t in enumerate(rules))
    layers=[('Fondo vivo','patrón de puntos o líneas que deriva'),('Ilustración','loop en reposo: respira, parpadea, gira'),('Material real','clip o foto recortado como sticker azul'),('Texto','se escribe y la cámara lo sigue'),('Marca','isotipo de agua y barra de progreso')]
    ly=''.join(f'<div style="flex:1;min-width:0;border-radius:16px;background:{B_};padding:14px 16px;display:flex;flex-direction:column;gap:4px"><span style="font-family:JetBrains Mono;font-weight:700;font-size:13px;color:{L}">CAPA {i+1}</span><span style="font-weight:800;font-size:18px;color:{BW}">{n}</span><span style="font-size:14px;line-height:1.3;color:{SUB}">{d}</span></div>' for i,(n,d) in enumerate(layers))
    body=f'''
<div style="position:absolute;left:80px;top:60px;right:80px;display:flex;justify-content:space-between;align-items:baseline">{label('Dirección elegida · B Globo · cómo se mueve',L,18)}{label('Storyboard · ¿y si la Tierra frena un segundo? · 35 s',SUB,14)}</div>
<div style="position:absolute;left:80px;top:120px;width:560px;display:flex;flex-direction:column;gap:16px">
<h2 style="margin:0 0 6px;font-family:Unbounded;font-weight:800;font-size:46px;line-height:1.05;color:{BW}">todo se mueve,<br><span style="background:{L};color:{B_};border-radius:16px;padding:0 12px">siempre</span></h2>{rl}</div>
<div style="position:absolute;left:700px;top:120px;display:flex;gap:22px">{''.join(f)}</div>
<div style="position:absolute;left:700px;top:880px;right:80px;display:flex;flex-direction:column;gap:10px">{label('Capas que siempre están vivas · algo nuevo pasa cada 1–2 s',L,13)}<div style="display:flex;gap:12px">{ly}</div></div>'''
    return page('B Globo — dirección de animación',2560,1080,body,BN)
extra={'B-manual.dc.html':board_manual(),'B-motion.dc.html':board_motion()}
for n,c in extra.items(): open(f'{ROOT}/{n}','w').write(c)
cv=json.load(open(f'{ROOT}/canvas.json'))
cv['boards']['B-manual.dc.html']={'x':2000,'y':0,'w':1920,'h':1080,'title':'B · Globo · manual de marca'}
cv['boards']['B-motion.dc.html']={'x':4000,'y':0,'w':2560,'h':1080,'title':'B · Globo · dirección de animación'}
cv['order']=['Main.dc.html','B-manual.dc.html','B-motion.dc.html']+[o for o in cv['order'] if o!='Main.dc.html']
cv['notes']['tituloElegida']={'x':2000,'y':-260,'text':'Dirección elegida · B Globo','kind':'title1','maxW':4560}
open(f'{ROOT}/canvas.json','w').write(json.dumps(cv,ensure_ascii=False,indent=2))
print({n:len(c) for n,c in extra.items()})
