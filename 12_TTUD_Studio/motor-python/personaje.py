"""TTUD · generador del personaje (propuesta v1).
El personaje está armado como un rig simple: torso + cabeza + extremidades como trazos
redondeados con ángulos, así cada pose y expresión sale de parámetros y queda editable
como SVG (capas con nombre) en Illustrator / After Effects."""
import math, sys

AZ = '#2340FF'; LI = '#C6F432'; LI_S = '#9FCB12'; NO = '#0A0F3D'; BL = '#FFFFFF'
PIEL = '#E8B08A'; PIEL_S = '#CF9169'; MEJ = '#F08F86'; LENGUA = '#E8576E'
JEAN = '#1B2470'; JEAN_S = '#141B57'

def P(x, y): return f'{x:.1f},{y:.1f}'

def limb(x0, y0, a1, l1, a2, l2, w, col, name, end=None):
    """Extremidad de dos segmentos. Ángulos en grados (0 = abajo, + = hacia la derecha/antihorario visual)."""
    r1 = math.radians(a1); x1 = x0 + math.sin(r1) * l1; y1 = y0 + math.cos(r1) * l1
    r2 = math.radians(a1 + a2); x2 = x1 + math.sin(r2) * l2; y2 = y1 + math.cos(r2) * l2
    s = (f'<g id="{name}"><path d="M{P(x0,y0)} L{P(x1,y1)} L{P(x2,y2)}" fill="none" stroke="{col}" '
         f'stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')
    if end: s += end(x2, y2, a1 + a2)
    return s + '</g>', (x2, y2)

def mano(x, y, a, abierta=False):
    s = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{PIEL}"/>'
    if abierta:
        for k in (-35, 0, 35):
            r = math.radians(a + k); s += (f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{x+math.sin(r)*26:.1f}" '
                                          f'y2="{y+math.cos(r)*26:.1f}" stroke="{PIEL}" stroke-width="11" stroke-linecap="round"/>')
    return s

def zapa(x, y, a, lado, mira=0):
    d = mira if mira else (1 if lado > 0 else -1)
    return (f'<g transform="translate({x:.1f},{y:.1f}) rotate({-a*0.35:.1f})">'
            f'<path d="M{-16*d},-6 Q{-18*d},-24 {6*d},-22 L{30*d},-12 Q{44*d},-6 {40*d},8 L{-18*d},8 Z" fill="{BL}"/>'
            f'<rect x="{min(-18*d,40*d)}" y="4" width="58" height="9" rx="4" fill="{AZ}"/>'
            f'<line x1="{0*d}" y1="-14" x2="{14*d}" y2="-10" stroke="{AZ}" stroke-width="4" stroke-linecap="round"/></g>')

def cara(expr, mirar=(0, 0)):
    """Ojos, cejas, boca, mejillas. Centro de la cabeza en (0,0)."""
    mx, my = mirar; s = ''
    ex = 38; ey = 4
    if expr in ('normal', 'curioso', 'sorpresa', 'miedo', 'piensa', 'feliz_abierto'):
        ry = {'sorpresa': 31, 'miedo': 30}.get(expr, 26)
        for sx in (-1, 1):
            s += f'<ellipse cx="{sx*ex}" cy="{ey}" rx="21" ry="{ry}" fill="{BL}"/>'
            pr = 8 if expr in ('sorpresa', 'miedo') else 11
            s += f'<circle cx="{sx*ex+mx}" cy="{ey+my}" r="{pr}" fill="{NO}"/>'
            s += f'<circle cx="{sx*ex+mx+4}" cy="{ey+my-5}" r="3.2" fill="{BL}"/>'
        if expr == 'curioso':  # un párpado a medio cerrar
            s += f'<path d="M{-ex-24},{ey-26} L{-ex+24},{ey-18} L{-ex+24},{ey-34} L{-ex-24},{ey-34} Z" fill="{PIEL}"/>'
    elif expr == 'risa':
        for sx in (-1, 1):
            s += f'<path d="M{sx*ex-18},{ey+4} Q{sx*ex},{ey-20} {sx*ex+18},{ey+4}" fill="none" stroke="{NO}" stroke-width="8" stroke-linecap="round"/>'
    # cejas
    cejas = {'normal': (0, 0), 'curioso': (6, -12), 'sorpresa': (-8, 0), 'miedo': (-6, 12),
             'piensa': (-4, -10), 'risa': (-2, 4), 'feliz_abierto': (-5, 0)}
    dy, tilt = cejas.get(expr, (0, 0))
    for sx in (-1, 1):
        t = tilt if sx < 0 else -tilt if expr in ('miedo',) else (tilt if expr != 'curioso' else -tilt)
        y0 = ey - 31 + dy
        s += (f'<path d="M{sx*ex-18},{y0 + (t/2 if sx<0 else -t/2):.1f} Q{sx*ex},{y0-6:.1f} {sx*ex+18},{y0 - (t/2 if sx<0 else -t/2):.1f}" '
              f'fill="none" stroke="{NO}" stroke-width="9" stroke-linecap="round"/>')
    # nariz y mejillas
    s += f'<path d="M-6,34 Q0,42 7,34" fill="none" stroke="{PIEL_S}" stroke-width="6" stroke-linecap="round"/>'
    for sx in (-1, 1): s += f'<ellipse cx="{sx*62}" cy="40" rx="15" ry="9" fill="{MEJ}" opacity="0.55"/>'
    # boca
    if expr == 'normal':
        s += f'<path d="M-18,46 Q0,60 18,46" fill="none" stroke="{NO}" stroke-width="7" stroke-linecap="round"/>'
    elif expr == 'curioso':
        s += f'<path d="M-12,50 Q6,56 20,44" fill="none" stroke="{NO}" stroke-width="7" stroke-linecap="round"/>'
    elif expr == 'piensa':
        s += f'<path d="M-6,52 L14,50" fill="none" stroke="{NO}" stroke-width="7" stroke-linecap="round"/>'
    elif expr in ('sorpresa', 'miedo'):
        h = 30 if expr == 'sorpresa' else 22
        s += f'<ellipse cx="0" cy="{50}" rx="{15 if expr=="sorpresa" else 22}" ry="{h/1.4:.1f}" fill="{NO}"/>'
        s += f'<ellipse cx="0" cy="{58}" rx="9" ry="5" fill="{LENGUA}"/>'
        if expr == 'miedo': s += f'<rect x="-16" y="38" width="32" height="7" rx="3" fill="{BL}"/>'
    elif expr in ('risa', 'feliz_abierto'):
        s += f'<path d="M-26,40 Q0,40 26,40 Q22,74 0,74 Q-22,74 -26,40 Z" fill="{NO}"/>'
        s += f'<path d="M-12,64 Q0,56 12,64 Q8,74 0,74 Q-8,74 -12,64 Z" fill="{LENGUA}"/>'
        s += f'<path d="M-24,41 L24,41 L22,48 L-22,48 Z" fill="{BL}"/>'
    return s

PELO_C = '#26318C'; PELO_O = '#05081F'
def pelo(viento=0):
    """Pelo azul noche simple con flequillito y mechoncitos arriba (claros y oscuros).
    Los costados terminan ARRIBA de la oreja para que el pelo no la atraviese."""
    w = viento * 0.2
    s = (f'<path d="M-103,-14 C-108,-80 -58,-112 4,-112 C68,-112 108,-80 103,-14 '
         f'C{98+w},-30 {88+w},-44 {72+w},-54 '
         f'Q{58+w},-40 {40+w},-48 Q{24+w},-36 {4+w},-46 Q{-14+w},-34 {-36+w},-48 '
         f'C-66,-46 -92,-34 -103,-14 Z" fill="{NO}"/>')
    # mechoncitos arriba: trazos curvos cortos, unos más claros y otros más oscuros
    # mechones que bajan desde la coronilla hacia el flequillo (siguen la dirección del pelo)
    mech = [(-18,-106,-46,-96,-58,-66,PELO_C,8), (12,-108,4,-90,-10,-62,PELO_C,7),
            (40,-102,46,-84,40,-62,PELO_O,7), (66,-90,76,-76,74,-58,PELO_C,6),
            (-48,-98,-70,-84,-80,-52,PELO_O,6), (-4,-100,-22,-88,-30,-70,PELO_O,5)]
    for x1,y1,cx,cy,x2,y2,c,sw in mech:
        s += f'<path d="M{x1+w},{y1} Q{cx+w},{cy} {x2+w},{y2}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
    return s

def cabeza(expr='normal', mirar=(0, 0), viento=0, punto=True):
    s = '<g id="cabeza">'
    s += f'<circle cx="-100" cy="10" r="16" fill="{PIEL}"/><circle cx="100" cy="10" r="16" fill="{PIEL}"/>'
    s += f'<ellipse cx="0" cy="0" rx="102" ry="98" fill="{PIEL}"/>'
    s += f'<path d="M99,24 A102,98 0 0 1 20,96 Q72,72 99,24 Z" fill="{PIEL_S}" opacity="0.5"/>'
    s += pelo(viento)
    s += f'<g id="cara">{cara(expr, mirar)}</g>'
    if punto:  # el punto del «?» flota como chispa lima
        s += f'<circle id="punto_pregunta" cx="{14 - viento*0.4:.1f}" cy="-88" r="0" fill="{LI}"/>'
    return s + '</g>'


def ik(sx, sy, tx, ty, l1, l2, abajo=True):
    """Codo por intersección de círculos; elige el codo más bajo (abajo=True) o más alto."""
    dx, dy = tx - sx, ty - sy; d = max(1e-3, min(math.hypot(dx, dy), l1 + l2 - 0.5))
    a = (l1*l1 - l2*l2 + d*d) / (2*d); h = math.sqrt(max(0, l1*l1 - a*a))
    ux, uy = dx / math.hypot(dx, dy), dy / math.hypot(dx, dy)
    mx, my = sx + ux*a, sy + uy*a
    c1 = (mx - uy*h, my + ux*h); c2 = (mx + uy*h, my - ux*h)
    if abajo in (True, False):
        e = max((c1, c2), key=lambda c: c[1]) if abajo else min((c1, c2), key=lambda c: c[1])
    else:  # abajo = +1 / -1 -> codo hacia afuera de ese lado
        e = max((c1, c2), key=lambda c: c[0]*abajo)
    tx2, ty2 = e[0] + (tx-e[0]) * l2 / math.hypot(tx-e[0], ty-e[1]), e[1] + (ty-e[1]) * l2 / math.hypot(tx-e[0], ty-e[1])
    return e, (tx2, ty2)

def brazo_dib(lado, p, key):
    """Brazo con manga lima (más gruesa arriba), puño y mano. Ángulos 'hacia afuera' positivos."""
    sx, sy = lado*74, -320; L1, L2 = 74, 70
    if ('ik_'+key) in p:
        tx, ty, abajo = p['ik_'+key]
        (ex, ey), (hx, hy) = ik(sx, sy, tx, ty, L1, L2, abajo)
    else:
        a1, a2 = p[key]; a1 *= lado; a2 *= lado
        r1 = math.radians(a1); ex, ey = sx + math.sin(r1)*L1, sy + math.cos(r1)*L1
        r2 = math.radians(a1 + a2); hx, hy = ex + math.sin(r2)*L2, ey + math.cos(r2)*L2
    ang = math.degrees(math.atan2(hx-ex, hy-ey))
    cx, cy = ex + (hx-ex)*0.82, ey + (hy-ey)*0.82
    g = f'<g id="brazo_{"izq" if lado<0 else "der"}">'
    # contorno de la manga en verde oscuro: separa el brazo del buzo cuando pasa por delante
    g += f'<polyline points="{sx:.1f},{sy:.1f} {ex:.1f},{ey:.1f} {cx:.1f},{cy:.1f}" fill="none" stroke="{LI_S}" stroke-width="45" stroke-linecap="round" stroke-linejoin="round"/>'
    g += f'<line x1="{sx:.1f}" y1="{sy:.1f}" x2="{ex:.1f}" y2="{ey:.1f}" stroke="{LI}" stroke-width="38" stroke-linecap="round"/>'
    g += f'<line x1="{ex:.1f}" y1="{ey:.1f}" x2="{cx:.1f}" y2="{cy:.1f}" stroke="{LI}" stroke-width="33" stroke-linecap="round"/>'
    g += f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="18" fill="{LI}"/>'
    g += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="16" fill="{LI_S}"/>'
    g += mano(hx, hy, ang, p.get('abierta_'+key, False))
    return g + '</g>'

def mano_pos(lado, p, key):
    sx, sy = lado*74, -320; L1, L2 = 74, 70
    if ('ik_'+key) in p:
        tx, ty, ab = p['ik_'+key]; return ik(sx, sy, tx, ty, L1, L2, ab)[1]
    a1, a2 = p[key]; a1 *= lado; a2 *= lado
    r1 = math.radians(a1); ex, ey = sx + math.sin(r1)*L1, sy + math.cos(r1)*L1
    r2 = math.radians(a1 + a2); return ex + math.sin(r2)*L2, ey + math.cos(r2)*L2

def delante(lado, p, key):
    """Brazo delante del torso si se pide, o si la mano termina sobre el buzo."""
    if p.get('frente' if lado > 0 else 'frente_bi') is not None:
        return bool(p.get('frente' if lado > 0 else 'frente_bi'))
    hx, hy = mano_pos(lado, p, key)
    return abs(hx) < 66 and -350 < hy < -150

def personaje(x, y, esc=1.0, pose=None, expr='normal', mirar=(0, 0), viento=0, punto_lima=False, rot=0, sombra=True):
    p = dict(bi=(14, -12), bd=(14, -12), pi=(6, -4), pd=(-6, 4), ai=True, ad=True)
    p.update(pose or {})
    s = f'<g transform="translate({x},{y}) rotate({rot}) scale({esc})">'
    if sombra: s += f'<ellipse cx="0" cy="6" rx="78" ry="12" fill="{NO}" opacity="0.25"/>'
    # piernas
    for lado, key in ((-1, 'pi'), (1, 'pd')):
        a1, a2 = p[key]
        g, end = limb(lado*30, -172, a1, 86, a2, 82, 36, JEAN, f'pierna_{"izq" if lado<0 else "der"}',
                      end=lambda X, Y, A, l=lado: zapa(X, Y, A, l, p.get('mira', 0)))
        s += g
    # brazo de atrás (izquierdo de la pantalla) va detrás del torso
    def brazo(lado, key): return brazo_dib(lado, p, key)
    fi, fd = delante(-1, p, 'bi'), delante(1, p, 'bd')
    if not fi: s += brazo(-1, 'bi')
    # torso (buzo)
    s += ('<g id="torso">'
          f'<path d="M-62,-344 Q0,-366 62,-344 Q84,-336 82,-300 L76,-176 Q74,-162 60,-160 L-60,-160 Q-74,-162 -76,-176 L-82,-300 Q-84,-336 -62,-344 Z" fill="{LI}"/>'
          f'<path d="M30,-350 Q84,-336 82,-300 L76,-176 Q74,-162 60,-160 L44,-160 Q66,-250 30,-350 Z" fill="{LI_S}" opacity="0.6"/>'
          f'<path d="M-44,-214 L44,-214 L52,-176 L-52,-176 Z" fill="{LI_S}"/>'
          f'<path d="M-60,-160 L60,-160 Q62,-150 52,-146 L-52,-146 Q-62,-150 -60,-160 Z" fill="{LI_S}"/>'
          # capucha detrás del cuello
          f'<path d="M-52,-350 Q0,-392 52,-350 Q30,-336 0,-338 Q-30,-336 -52,-350 Z" fill="{LI_S}"/>'
          # cordones
          f'<line x1="-16" y1="-336" x2="-20" y2="-292" stroke="{BL}" stroke-width="5" stroke-linecap="round"/>'
          f'<line x1="16" y1="-336" x2="20" y2="-292" stroke="{BL}" stroke-width="5" stroke-linecap="round"/>'
          # isotipo globo en el pecho
          f'<g transform="translate(-34,-282)"><path d="M0,0 Q0,-16 16,-16 L36,-16 Q52,-16 52,0 Q52,16 36,16 L18,16 L8,26 L10,16 Q0,14 0,0 Z" fill="{AZ}"/>'
          f'<text x="26" y="7" font-family="Anton" font-size="20" fill="{LI}" text-anchor="middle">?</text></g>'
          '</g>')
    s += f'<rect x="-16" y="-368" width="32" height="24" fill="{PIEL_S}"/>'
    if not fd: s += brazo(1, 'bd')
    s += f'<g transform="translate(0,-462) rotate({p.get("cabeza_rot", 0)},0,90)">{cabeza(expr, mirar, viento)}</g>'
    if fd: s += brazo(1, 'bd')
    if fi: s += brazo(-1, 'bi')
    if punto_lima:
        s += f'<circle cx="{40 - viento*0.4:.1f}" cy="-590" r="11" fill="{LI}"/><circle cx="{40 - viento*0.4:.1f}" cy="-590" r="20" fill="{LI}" opacity="0.25"/>'
    return s + '</g>'

# ---------- hoja de personaje ----------
W, H = 2400, 1500
def txt(x, y, t, size, col=BL, fam='Anton', anchor='start', op=1, ls=0):
    return (f'<text x="{x}" y="{y}" font-family="{fam}" font-size="{size}" fill="{col}" text-anchor="{anchor}" '
            f'opacity="{op}" letter-spacing="{ls}">{t}</text>')

def hoja():
    s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">']
    s.append(f'<rect width="{W}" height="{H}" fill="{AZ}"/>')
    s.append('<g id="fondo_puntos" opacity="0.18">' + ''.join(
        f'<circle cx="{x}" cy="{y}" r="3" fill="{BL}"/>' for x in range(30, W, 60) for y in range(30, H, 60)) + '</g>')
    s.append(txt(80, 130, 'EL PERSONAJE DE TE TIRO UNA DUDA', 78))
    s.append(txt(84, 182, 'Aprobado el 16/12/2026 · rig v7 · 3 cabezas de alto · nombre a definir', 30, LI, 'Inter', op=1))
    # panel principal
    s.append(f'<rect x="70" y="230" width="760" height="1190" rx="48" fill="{NO}" opacity="0.28"/>')
    s.append(personaje(450, 1290, 1.45, expr='normal', mirar=(0, 0), punto_lima=False,
                       pose=dict(bi=(10, -10), bd=(10, -10))))
    s.append(txt(110, 300, 'BASE', 44, LI)); s.append(txt(110, 340, 'pose neutra, brazos relajados', 24, BL, 'Inter', op=0.85))
    # poses
    poses = [
        ('SALUDA', dict(bd=(140, 30), abierta_bd=True), 'feliz_abierto', (0, 0), 0, 0),
        ('¡SALE VOLANDO!', dict(bi=(155, 20), bd=(150, -20), pi=(60, 40), pd=(20, 60), abierta_bi=True, abierta_bd=True), 'miedo', (-8, 0), 40, -18),
        ('PIENSA', dict(ik_bd=(104, -452, 1), ik_bi=(-84, -196, -1)), 'piensa', (8, -10), 0, 0),
    ]
    for i, (nom, pose, ex, mi, vi, rot) in enumerate(poses):
        x0 = 880 + i * 500
        s.append(f'<rect x="{x0}" y="230" width="470" height="740" rx="40" fill="{NO}" opacity="0.28"/>')
        if vi:  # líneas de velocidad detrás del personaje
            for k in range(5):
                y = 470 + k * 62
                s.append(f'<line x1="{x0+28}" y1="{y}" x2="{x0+120+k*10}" y2="{y}" stroke="{BL}" stroke-width="8" stroke-linecap="round" opacity="0.6"/>')
        s.append(personaje(x0 + 255 + (40 if vi else 0), 900, 0.95, pose=pose, expr=ex, mirar=mi, viento=vi, rot=rot, punto_lima=(nom == 'PIENSA')))
        s.append(txt(x0 + 30, 290, nom, 40, LI))
    # expresiones
    s.append(f'<rect x="880" y="1000" width="1450" height="270" rx="40" fill="{NO}" opacity="0.28"/>')
    s.append(txt(910, 1050, 'EXPRESIONES', 36, LI))
    exprs = [('normal', 'tranqui'), ('curioso', 'curioso'), ('sorpresa', '¿¡qué!?'), ('miedo', 'miedo'), ('risa', 'risa'), ('piensa', 'piensa')]
    for i, (e, lab) in enumerate(exprs):
        cx = 1010 + i * 225
        s.append(f'<g transform="translate({cx},1170) scale(0.62)">{cabeza(e)}</g>')
        s.append(txt(cx, 1258, lab, 22, BL, 'Inter', 'middle', 0.85))
    # paleta
    s.append(txt(880, 1350, 'PALETA', 30, LI))
    sw = [(LI, 'buzo #C6F432'), (LI_S, 'sombra #9FCB12'), (NO, 'pelo #0A0F3D'), (JEAN, 'jean #1B2470'), (PIEL, 'piel #E8B08A'), (BL, 'zapas #FFFFFF'), (AZ, 'suela #2340FF')]
    for i, (c, lab) in enumerate(sw):
        x = 1000 + i * 190
        nm, hx = lab.split(' ')
        s.append(f'<rect x="{x}" y="1312" width="48" height="48" rx="12" fill="{c}" stroke="{BL}" stroke-width="3"/>')
        s.append(txt(x + 60, 1334, nm, 20, BL, 'Inter', op=0.95))
        s.append(txt(x + 60, 1358, hx, 18, LI, 'Inter', op=0.95))
    s.append('</svg>')
    return '\n'.join(s)

if __name__ == '__main__':
    open(sys.argv[1], 'w', encoding='utf-8').write(hoja())
