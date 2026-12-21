"""TTUD · Short 01 «¿Y si la Tierra frena un segundo?» — escenas, cámara, subtítulos y render."""
import math, sys, subprocess, os, re
import numpy as np, cairocffi as cairo
from motor import *

DUR = 74.6
# frases de la locución (s) medidas sobre la toma de Lionel (v1, 72,9 s)
SEG = [(0.0, 0.84, "Te tiro una duda:"), (1.54, 3.20, "¿qué pasaría si la Tierra frenara…"), (3.52, 4.18, "un segundo?"),
       (5.14, 6.52, "Ahora mismo estás girando."), (7.0, 7.66, "En el ecuador,"), (7.92, 10.02, "a casi mil setecientos kilómetros por hora."),
       (10.64, 11.56, "Y aunque no lo sientas,"), (11.84, 14.1, "vos también vas a cientos de kilómetros por hora."),
       (14.9, 16.3, "Si el planeta frena de golpe,"), (16.64, 17.02, "vos no."), (17.54, 19.0, "Seguís de largo hacia el este,"),
       (19.32, 20.42, "más rápido que un avión."), (21.08, 21.66, "Autos,"), (21.82, 22.36, "casas,"), (22.52, 23.04, "árboles:"),
       (23.46, 25.78, "todo lo que no esté agarrado a la roca sale volando."), (26.3, 27.1, "Y el aire también:"),
       (27.48, 29.96, "vientos de más de mil seiscientos kilómetros por hora."), (30.62, 32.24, "El huracán más fuerte que se midió,"),
       (32.38, 32.94, "Patricia,"), (33.26, 34.88, "llegó a trescientos cuarenta y cinco."), (35.68, 37.22, "Los océanos se salen de su lugar:"),
       (37.58, 39.28, "olas gigantes contra las costas,"), (39.58, 41.14, "y terremotos en todo el planeta."),
       (41.86, 42.9, "¿Sobreviviría alguien?"), (43.52, 44.08, "Casi nadie."), (44.58, 46.86, "Solo quien esté cerca de los polos aguantaría el golpe…"),
       (47.32, 49.88, "y después tendría que sobrevivir a todo lo demás."), (50.56, 51.56, "Y si se quedara quieta,"),
       (51.9, 53.32, "un día duraría un año:"), (53.78, 54.78, "seis meses de sol,"), (55.02, 55.74, "y seis de noche."),
       (56.4, 57.92, "El agua se iría hacia los polos…"), (58.32, 61.48, "y en el ecuador aparecería un supercontinente gigante."),
       (62.24, 62.58, "Tranqui:"), (62.94, 64.42, "no hay nada que pueda frenarla así."), (64.96, 66.84, "Lo que sí pasa es que frena solita…"),
       (67.28, 69.44, "menos de dos milésimas de segundo por siglo."), (70.18, 70.98, "Ahora te toca a vos:"), (71.42, 72.7, "tirame una duda en los comentarios.")]

def palabras():
    out = []
    for t0, t1, txt in SEG:
        ws = txt.split(); tot = sum(len(w) + 1 for w in ws); acc = 0
        for w in ws:
            a = t0 + (t1 - t0) * acc / tot; acc += len(w) + 1; b = t0 + (t1 - t0) * acc / tot
            out.append((a, b, w, t0, t1))
    return out
PAL = palabras()

def subtitulos(ctx, t):
    """Frase actual en blanco; la palabra que se dice va en una pastilla lima."""
    cur = [p for p in PAL if p[3] - 0.05 <= t <= p[4] + 0.35]
    if not cur: return
    t0, t1 = cur[0][3], cur[0][4]
    ws = [p for p in PAL if p[3] == t0]
    font(ctx, 52, 'Inter', bold=True)
    sp = ctx.text_extents(' ')[4]*1.9
    lines, line, wline = [], [], 0
    for p in ws:
        w = ctx.text_extents(p[2])[4]
        if line and wline + w > 900: lines.append((line, wline)); line, wline = [], 0
        line.append((p, w)); wline += w + sp
    if line: lines.append((line, wline))
    a = clamp(lin(t, t0 - 0.05, t0 + 0.1)) * (1 - lin(t, t1 + 0.2, t1 + 0.35))
    y = 1690 - (len(lines) - 1) * 36
    bw = max(wl for _, wl in lines) + 40
    pill(ctx, W/2, 1690 - 17 + (len(lines)-1)*36 - (len(lines)-1)*36, 1, 1, NO, 0)
    ctx.save(); r = 36; x0 = W/2 - bw/2; y0 = y - 62; hh = 72*len(lines) + 20
    ctx.new_sub_path(); ctx.arc(x0 + r, y0 + r, r, math.pi, 1.5*math.pi); ctx.arc(x0 + bw - r, y0 + r, r, 1.5*math.pi, 0)
    ctx.arc(x0 + bw - r, y0 + hh - r, r, 0, .5*math.pi); ctx.arc(x0 + r, y0 + hh - r, r, .5*math.pi, math.pi); ctx.close_path()
    ctx.set_source_rgba(0.02, 0.03, 0.12, 0.72*a); ctx.fill(); ctx.restore()
    for line, wl in lines:
        x = W/2 - (wl - sp)/2
        for p, w in line:
            activa = p[0] <= t < p[1] + 0.06
            if activa:
                pill(ctx, x + w/2, y - 17, w + 24, 66, LI, a)
            ctx.move_to(x + 2, y + 4); ctx.set_source_rgba(*NO, 0.4*a*(not activa)); ctx.show_text(p[2])
            ctx.move_to(x, y); ctx.set_source_rgba(*(NO if activa else BL), a); ctx.show_text(p[2])
            x += w + sp
        y += 72

# ---------- iconos de marca ----------
def casa(ctx, c=LI, techo=NO):
    ctx.rectangle(-70, -110, 140, 110); ctx.set_source_rgb(0.2, 0.27, 0.7); ctx.fill()
    ctx.move_to(-90, -105); ctx.line_to(0, -185); ctx.line_to(90, -105); ctx.close_path(); ctx.set_source_rgb(0.1, 0.13, 0.42); ctx.fill()
    ctx.rectangle(-18, -60, 36, 60); ctx.set_source_rgb(0.04, 0.06, 0.2); ctx.fill()
    for wx in (-41, 41):
        g = cairo.RadialGradient(wx, -77, 4, wx, -77, 46); g.add_color_stop_rgba(0, *c, 0.45); g.add_color_stop_rgba(1, *c, 0)
        ctx.arc(wx, -77, 46, 0, 2*math.pi); ctx.set_source(g); ctx.fill()
    ctx.rectangle(-55, -90, 28, 26); ctx.rectangle(27, -90, 28, 26); ctx.set_source_rgb(*c); ctx.fill()

def arbol(ctx):
    ctx.rectangle(-12, -70, 24, 70); ctx.set_source_rgb(*NO); ctx.fill()
    for (x, y, r) in ((0, -150, 70), (-45, -110, 48), (45, -110, 48)):
        ctx.arc(x, y, r, 0, 2*math.pi); ctx.set_source_rgb(0.1, 0.24, 0.2); ctx.fill()
    ctx.arc(26, -168, 30, 0, 2*math.pi); ctx.set_source_rgba(*LI, 0.55); ctx.fill()

def auto(ctx, color=(0.82, 0.86, 1.0)):
    ctx.new_sub_path(); ctx.move_to(-100, -30); ctx.line_to(-100, -70); ctx.curve_to(-100, -80, -90, -84, -80, -84)
    ctx.line_to(-50, -84); ctx.line_to(-25, -120); ctx.line_to(45, -120); ctx.line_to(75, -84); ctx.line_to(95, -80)
    ctx.curve_to(105, -78, 108, -70, 108, -60); ctx.line_to(108, -30); ctx.close_path(); ctx.set_source_rgb(*color); ctx.fill()
    ctx.move_to(-15, -112); ctx.line_to(35, -112); ctx.line_to(58, -86); ctx.line_to(-32, -86); ctx.close_path(); ctx.set_source_rgb(*AZ); ctx.fill()
    g = cairo.LinearGradient(108, -60, 260, -60); g.add_color_stop_rgba(0, *LI, 0.6); g.add_color_stop_rgba(1, *LI, 0)
    ctx.move_to(104, -62); ctx.line_to(260, -100); ctx.line_to(260, -10); ctx.close_path(); ctx.set_source(g); ctx.fill()
    for x in (-55, 62):
        ctx.arc(x, -28, 26, 0, 2*math.pi); ctx.set_source_rgb(*NO); ctx.fill()
        ctx.arc(x, -28, 10, 0, 2*math.pi); ctx.set_source_rgb(*LI); ctx.fill()

def avion(ctx, color=BL):
    ctx.save(); ctx.scale(1.2, 1.2)
    ctx.new_sub_path(); ctx.move_to(-120, 0); ctx.curve_to(-120, -14, -100, -18, -80, -18); ctx.line_to(90, -18)
    ctx.curve_to(120, -18, 135, -8, 140, 0); ctx.curve_to(135, 8, 120, 18, 90, 18); ctx.line_to(-80, 18); ctx.curve_to(-100, 18, -120, 14, -120, 0)
    ctx.set_source_rgb(*color); ctx.fill()
    ctx.move_to(10, -10); ctx.line_to(-30, -80); ctx.line_to(-5, -80); ctx.line_to(50, -10); ctx.close_path(); ctx.fill()
    ctx.move_to(10, 10); ctx.line_to(-30, 80); ctx.line_to(-5, 80); ctx.line_to(50, 10); ctx.close_path(); ctx.fill()
    ctx.move_to(-95, -12); ctx.line_to(-120, -55); ctx.line_to(-102, -55); ctx.line_to(-75, -12); ctx.close_path(); ctx.fill()
    for i in range(6): ctx.arc(70 - i*26, -4, 5, 0, 2*math.pi); ctx.new_sub_path()
    ctx.set_source_rgb(*AZ); ctx.fill(); ctx.restore()

def huracan(ctx, t, r=110):
    ctx.save(); ctx.rotate(-t*4)
    for k in range(3):
        ctx.save(); ctx.rotate(k*2*math.pi/3)
        ctx.move_to(0, 0); ctx.curve_to(r*0.6, -r*0.2, r*0.9, -r*0.8, r*0.2, -r*1.05)
        ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgb(*BL); ctx.stroke(); ctx.restore()
    ctx.arc(0, 0, 22, 0, 2*math.pi); ctx.set_source_rgb(*AZ); ctx.fill(); ctx.restore()

def nube(ctx, x, y, s, c=(0.16, 0.2, 0.45), a=1.0):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    for (cx, cy, r) in ((-60, 0, 50), (0, -30, 70), (70, -5, 55), (20, 15, 55)):
        ctx.arc(cx, cy, r, 0, 2*math.pi); ctx.new_sub_path()
    ctx.set_source_rgba(*c, a); ctx.fill(); ctx.restore()

def rayo(ctx, x, y, s, a):
    ctx.save(); ctx.translate(x, y); ctx.scale(s, s)
    ctx.move_to(0, 0); ctx.line_to(-30, 90); ctx.line_to(5, 90); ctx.line_to(-20, 190); ctx.line_to(45, 70); ctx.line_to(10, 70); ctx.line_to(35, 0); ctx.close_path()
    ctx.set_source_rgba(*LI, a); ctx.fill(); ctx.restore()

def sol(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y)
    ctx.rotate(t*0.6)
    for i in range(12):
        ctx.rotate(math.pi/6); ctx.move_to(r*1.25, -9); ctx.line_to(r*1.6, 0); ctx.line_to(r*1.25, 9); ctx.close_path()
    ctx.set_source_rgb(*LI); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.fill(); ctx.restore()

def luna(ctx, x, y, r):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgb(*BL); ctx.fill()
    ctx.arc(r*0.45, -r*0.25, r*0.9, 0, 2*math.pi); ctx.set_source_rgb(*NOCHE); ctx.fill(); ctx.restore()

def reloj(ctx, x, y, r, t):
    ctx.save(); ctx.translate(x, y)
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_source_rgb(*BL); ctx.fill()
    ctx.arc(0, 0, r, 0, 2*math.pi); ctx.set_line_width(14); ctx.set_source_rgb(*NO); ctx.stroke()
    for i in range(12):
        a = i*math.pi/6; ctx.move_to(math.sin(a)*r*0.78, -math.cos(a)*r*0.78); ctx.line_to(math.sin(a)*r*0.88, -math.cos(a)*r*0.88)
        ctx.set_line_width(6); ctx.stroke()
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    a = t*0.3; ctx.move_to(0, 0); ctx.line_to(math.sin(a)*r*0.45, -math.cos(a)*r*0.45); ctx.set_line_width(12); ctx.stroke()
    a = t*3; ctx.move_to(0, 0); ctx.line_to(math.sin(a)*r*0.7, -math.cos(a)*r*0.7); ctx.set_source_rgb(*AZ); ctx.set_line_width(8); ctx.stroke()
    ctx.arc(0, 0, 12, 0, 2*math.pi); ctx.set_source_rgb(*LI); ctx.fill(); ctx.restore()

def anillo_ecuador(ctx, cx, cy, R, t, a, incl=23.4, vista=-8):
    """Ecuador proyectado: elipse inclinada; la mitad de atrás punteada y tenue."""
    ry = R*math.sin(math.radians(abs(vista)) + 0.06)
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(math.radians(incl))
    ctx.save(); ctx.scale(1, ry/R); ctx.arc(0, 0, R, math.pi, 2*math.pi); ctx.restore()
    ctx.set_dash([18, 16]); ctx.set_line_width(8); ctx.set_source_rgba(*LI, a*0.5); ctx.stroke(); ctx.set_dash([])
    ctx.save(); ctx.scale(1, ry/R); ctx.arc(0, 0, R, 0, math.pi*lin(t, 0, 1)); ctx.restore()
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_source_rgba(*LI, a); ctx.stroke()
    ctx.restore()

def contador(t, t0, t1, v0, v1):
    return int(round(mix(v0, v1, eo(lin(t, t0, t1)))))

def miles(n): return f"{n:,}".replace(",", ".")

# ---------- personaje: poses ----------
REPOSO = dict(bi=(10, -10), bd=(10, -10))
RASCA = dict(bi=(10, -10), ik_bd=(104, -452, 1))
BRAZOS_ABIERTOS = dict(bi=(80, 20), bd=(80, 20))
VOLANDO = dict(bi=(155, 20), bd=(150, -20), pi=(60, 40), pd=(20, 60), abierta_bi=True, abierta_bd=True)
AGARRADO = dict(bi=(170, 0), bd=(165, 10), pi=(-20, 10), pd=(10, 20), abierta_bi=True, abierta_bd=True)
CINTURA = dict(ik_bd=(84, -196, 1), ik_bi=(-84, -196, -1))
SALUDA = dict(bi=(10, -10), bd=(140, 30), abierta_bd=True)
SALUDA2 = dict(bi=(10, -10), bd=(120, 50), abierta_bd=True)
MIEDO = dict(bi=(40, -130), bd=(40, -130), abierta_bi=True, abierta_bd=True)

# ---------- escenas ----------
def esc1(ctx, t):  # 0–4.9 gancho
    # tierra chiquita girando detrás
    a = eo(lin(t, 0.2, 0.8))
    if a > 0:
        paint_surf(ctx, tierra_surface(520, giro=t*30), 760, 1050, 0.75*a, a)
    keys = [(0, REPOSO, 'normal'), (1.4, RASCA, 'curioso'), (3.5, BRAZOS_ABIERTOS, 'sorpresa')]
    k = back(lin(t, 0.05, 0.45))
    if k > 0: draw_pj(ctx, 360, 1560, 1.25*k, keys, t)
    texto(ctx, "TE TIRO UNA DUDA", W/2, 330, 78, LI, t, 0.05, salida=1.45)
    texto(ctx, "¿Y SI LA TIERRA", W/2, 360, 120, BL, t, 1.54)
    texto(ctx, "FRENARA", W/2, 560, 250, LI, t, 2.35, contorno=NO)
    texto(ctx, "UN SEGUNDO?", W/2, 770, 175, BL, t, 3.52, contorno=NO, rot=-0.03)

def cam1(t):
    z = 1 + 0.05*eio(lin(t, 0, 3.4)) + 0.1*eo(lin(t, 3.5, 4.3))
    return z, W/2, mix(960, 800, eo(lin(t, 3.5, 4.3))), 0

# escena 2+3: la Tierra gira, vos encima, frena, salís volando
FRENO = 16.0
def giro_tierra(t):
    if t < FRENO: return t*22
    d = t - FRENO
    return FRENO*22 + 9*(1 - math.exp(-d*14)) * math.cos(d*22) * 0 + 6*math.sin(min(d, 0.6)*math.pi/0.6)*math.exp(-d*5)

def esc2(ctx, t):  # 4.9–20.8
    if t > FRENO: lineas_vel(ctx, t, 16, 0.45*clamp(lin(t, FRENO, FRENO+0.2)) * (1 - lin(t, 19.8, 20.6)), seed=3)
    R = 430; cx = W/2
    cy = 1180 + 270*eio(lin(t, 10.3, 11.2)) - 270*eio(lin(t, 16.7, 18.0)) + 900*eio(lin(t, 18.9, 19.5))
    # squash del frenazo
    d = t - FRENO
    sx = sy = 1.0
    if d > 0:
        e = math.exp(-d*6)*math.sin(d*28)
        sx, sy = 1 + 0.09*e, 1 - 0.07*e
    ent = back(lin(t, 4.9, 5.4), 1.4)
    eq = clamp(lin(t, 7.0, 7.4)) * (1 - lin(t, 10.4, 10.8)) if 7.0 <= t < 10.8 else 0.0
    s = tierra_surface(900, giro=giro_tierra(t), ecuador=round(eq, 1))
    ent = max(ent, 1e-3)
    ctx.save(); ctx.translate(cx, cy); ctx.scale(sx*ent, sy*ent)
    halo(ctx, 0, 0, R, AZ, 0.55)
    paint_surf(ctx, s, 0, 0, (2*R)/900*1.064)
    ctx.restore()
    # textos
    texto(ctx, "AHORA MISMO", W/2, 300, 92, BL, t, 5.14, salida=6.9)
    texto(ctx, "ESTÁS GIRANDO", W/2, 440, 150, LI, t, 5.6, salida=6.9, contorno=NO)
    texto(ctx, "EN EL ECUADOR", W/2, 300, 80, BL, t, 7.0, salida=10.5)
    if 7.92 <= t < 10.7:
        n = contador(t, 7.92, 9.6, 0, 1700)
        texto(ctx, f"{miles(n)} KM/H", W/2, 470, 210, LI, t, 7.92, salida=10.5, contorno=NO)
    texto(ctx, "Y VOS TAMBIÉN", W/2, 300, 96, BL, t, 11.84, salida=14.7)
    texto(ctx, "CIENTOS DE KM/H", W/2, 440, 150, LI, t, 12.6, salida=14.7, contorno=NO)
    texto(ctx, "SI EL PLANETA", W/2, 300, 100, BL, t, 14.9, salida=16.55)
    texto(ctx, "FRENA DE GOLPE", W/2, 450, 165, LI, t, 15.55, salida=16.55, contorno=NO, rot=-0.04)
    texto(ctx, "VOS NO.", W/2, 380, 230, BL, t, 16.64, salida=17.5, contorno=NO)
    texto(ctx, "SEGUÍS DE LARGO", W/2, 300, 110, BL, t, 17.54, salida=20.6)
    texto(ctx, "HACIA EL ESTE →", W/2, 440, 130, LI, t, 18.2, salida=20.6, contorno=NO)
    texto(ctx, "MÁS RÁPIDO QUE UN AVIÓN", W/2, 600, 92, BL, t, 19.32, salida=20.6)
    # personaje: aparece arriba de la Tierra en 10.64; sale volando en el frenazo
    if t >= 10.64:
        top = cy - R*ent*sy
        if t < FRENO + 0.55:
            k = back(lin(t, 10.64, 11.0))
            keys = [(10.64, BRAZOS_ABIERTOS, 'feliz_abierto'), (13.0, dict(bi=(60, 30), bd=(100, 10)), 'normal'),
                    (FRENO - 0.1, dict(bi=(60, 30), bd=(100, 10)), 'normal'), (FRENO + 0.05, BRAZOS_ABIERTOS, 'sorpresa')]
            sway = math.sin(t*3)*0.06
            lean = 0.25*eo(lin(t, FRENO, FRENO + 0.5))
            draw_pj(ctx, cx + 40*lean, top + 4, 0.72*k, keys, t, rot=sway + lean, sombra=False)
            if t > FRENO - 0.5 and t < FRENO: pass
        else:
            d2 = t - (FRENO + 0.55)
            x = cx + 40 + d2*620 + 120*d2*d2
            y = top - 60 - 520*eo(clamp(d2/1.2)) + 220*clamp(d2 - 1.6)**2
            rot = 0.4 + d2*1.4
            keys = [(0, VOLANDO, 'miedo')]
            if x < W + 400:
                draw_pj(ctx, x, y, 0.72, keys, t, rot=rot, viento=40, sombra=False)
                lineas_vel(ctx, t, 6, 0.7, y - 300, y + 100, vel=3000, seed=9)
    # avión vs vos: el avión va lento, vos lo pasás
    if t > 19.1:
        k = lin(t, 19.1, 20.9)
        ctx.save(); ctx.translate(mix(-300, 640, k), 1000); avion(ctx); ctx.restore()
        texto(ctx, "AVIÓN ≈ 900 KM/H", mix(-300, 640, k), 1150, 54, BL, t, 19.3, fam='Inter')
        xk = mix(-500, 1500, eio(lin(t, 19.4, 20.8)))
        lineas_vel(ctx, t, 8, 0.8, 760, 1000, vel=3400, seed=13)
        draw_pj(ctx, xk, 980, 0.62, [(0, VOLANDO, 'miedo')], t, rot=1.2, viento=40, sombra=False)

def cam2(t):
    z = 1.0 + 0.06*eio(lin(t, 7.0, 9.6)) - 0.06*eio(lin(t, 10.3, 11.2))
    cy = 960
    return z, W/2, cy, 0

# escena 4: ciudad que sale volando
def esc3(ctx, t):  # 20.8–26.0
    gy = 1330
    ctx.rectangle(0, gy, W, H - gy); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.85); ctx.fill()
    ctx.rectangle(0, gy, W, 14); ctx.set_source_rgb(*LI); ctx.fill()
    vuela = 23.46
    objs = [(21.08, 'auto', 300, 1.15), (21.08, 'auto', 800, 1.05), (21.82, 'casa', 160, 1.45), (21.82, 'casa', 540, 1.7),
            (21.82, 'casa', 930, 1.4), (22.52, 'arbol', 355, 1.3), (22.52, 'arbol', 740, 1.45)]
    orden = sorted(objs, key=lambda o: {'casa': 0, 'arbol': 1, 'auto': 2}[o[1]])
    for i, (t0, kind, x, s) in enumerate(orden):
        if t < t0: continue
        k = back(lin(t, t0, t0 + 0.3))
        dx = dy = rot = 0
        if t > vuela + i*0.06:
            d = t - vuela - i*0.06
            dx = 900*d + 600*d*d; dy = -380*eo(clamp(d/0.9)) * (0.6 + 0.4*(i % 3)) + 60*d*d; rot = d*(2.2 + i*0.5)
        if s*k < 1e-3: continue
        ctx.save(); ctx.translate(x + dx, gy + dy); ctx.rotate(rot); ctx.scale(s*k, s*k)
        {'casa': casa, 'arbol': arbol, 'auto': auto}[kind](ctx); ctx.restore()
    if t > vuela: lineas_vel(ctx, t, 18, 0.55*clamp(lin(t, vuela, vuela + 0.3)), seed=5)
    texto(ctx, "AUTOS", 270, 860, 120, BL, t, 21.08, salida=23.4)
    texto(ctx, "CASAS", 540, 640, 150, LI, t, 21.82, salida=23.4, contorno=NO)
    texto(ctx, "ÁRBOLES", 760, 440, 130, BL, t, 22.52, salida=23.4)
    texto(ctx, "TODO", W/2, 420, 220, BL, t, 23.46, contorno=NO)
    texto(ctx, "SALE VOLANDO", W/2, 640, 180, LI, t, 24.4, contorno=NO, rot=-0.04)

def cam3(t):
    return 1.0 + 0.05*eio(lin(t, 20.8, 23.4)) + 0.08*eo(lin(t, 23.46, 24.2)), W/2, 960, 0

# escena 5: viento y Patricia
def esc4(ctx, t):  # 26.0–35.4
    lineas_vel(ctx, t, 30, 0.5, vel=3400, seed=11, grosor=10)
    texto(ctx, "Y EL AIRE", W/2, 300, 110, BL, t, 26.3, salida=27.4)
    texto(ctx, "TAMBIÉN", W/2, 450, 170, LI, t, 26.7, salida=27.4, contorno=NO)
    texto(ctx, "VIENTOS DE MÁS DE", W/2, 280, 84, BL, t, 27.48, salida=30.5)
    if 27.48 <= t < 30.7:
        n = contador(t, 27.9, 29.6, 0, 1600)
        texto(ctx, f"{miles(n)} KM/H", W/2, 440, 220, LI, t, 27.9, salida=30.5, contorno=NO)
    # barras comparativas
    if t >= 30.62:
        x0 = 90
        a1 = eo(lin(t, 32.38, 33.4)); a2 = eo(lin(t, 33.4, 34.6))
        ctx.save(); ctx.translate(W/2, 640); huracan(ctx, t, max(1, 150*back(lin(t, 30.62, 31.0)))); ctx.restore()
        texto(ctx, "EL HURACÁN MÁS FUERTE", W/2, 300, 110, BL, t, 30.62)
        texto(ctx, "QUE SE MIDIÓ", W/2, 420, 90, LI, t, 31.0)
        texto(ctx, "PATRICIA · 2015", x0, 960, 70, BL, t, 32.38, anchor=0)
        # barra Patricia (345) y barra 1.600
        full = 900
        w1 = full*345/1600*a1; w2 = full*a2
        if a1 > 0:
            ctx.rectangle(x0, 1020, w1, 110); ctx.set_source_rgb(*BL); ctx.fill()
            texto(ctx, f"{contador(t, 32.38, 33.4, 0, 345)} KM/H", x0 + w1 + 24, 1075, 76, BL, t, 32.6, anchor=0)
        if a2 > 0:
            ctx.rectangle(x0, 1180, w2, 110); ctx.set_source_rgb(*LI); ctx.fill()
            texto(ctx, "+1.600 KM/H", x0 + 30, 1235, 80, NO, t, 34.0, anchor=0, sombra=False)
            texto(ctx, "SI LA TIERRA FRENA", x0, 1350, 56, LI, t, 34.0, anchor=0, fam='Inter')
    # personaje agarrado de un poste, flameando
    if 26.3 <= t < 30.62:
        px = 330
        ctx.rectangle(px - 12, 1000, 24, 600); ctx.set_source_rgb(*NO); ctx.fill()
        ctx.arc(px, 990, 30, 0, 2*math.pi); ctx.set_source_rgb(*LI); ctx.fill()
        flap = math.sin(t*28)*0.06
        draw_pj(ctx, px + 380, 1085, 0.62, [(0, AGARRADO, 'miedo')], t, rot=-1.5 + flap, viento=40, sombra=False,
                alpha=clamp(lin(t, 26.3, 26.5)) * (1 - lin(t, 30.4, 30.62)))

def cam4(t):
    sh = math.sin(t*41)*4
    return 1.0 + 0.04*math.sin(t*0.8), W/2 + sh, 960, 0

# escena 6: océanos y terremotos
def esc5(ctx, t):  # 35.4–41.5
    gy = 1300
    # costa con casitas
    ctx.rectangle(0, gy, W, H - gy); ctx.set_source_rgba(0.02, 0.03, 0.1, 0.85); ctx.fill()
    for i, x in enumerate((560, 780, 980)):
        ctx.save(); ctx.translate(x, gy); ctx.scale(0.95, 0.95); casa(ctx); ctx.restore()
    # mar subiendo y ola
    k = eio(lin(t, 35.68, 37.4)); kw = eo(lin(t, 37.58, 39.3))
    lvl = gy + 160 - 120*k
    ctx.move_to(0, H); ctx.line_to(0, lvl)
    for x in range(0, W + 40, 40):
        ctx.line_to(x, lvl + math.sin(x*0.02 + t*5)*14)
    ctx.line_to(W, H); ctx.close_path(); ctx.set_source_rgb(0.08, 0.13, 0.5); ctx.fill()
    if kw > 0:
        crest = mix(-500, W + 300, kw)
        hgt = 380*math.sin(math.pi*min(1, kw*1.2)) + 120
        ctx.move_to(-600, H); ctx.line_to(-600, lvl)
        ctx.line_to(crest - 520, lvl - hgt*0.3)
        ctx.curve_to(crest - 300, lvl - hgt, crest + 80, lvl - hgt*1.05, crest + 160, lvl - hgt*0.75)
        ctx.curve_to(crest + 60, lvl - hgt*0.78, crest + 10, lvl - hgt*0.55, crest + 90, lvl - hgt*0.42)
        ctx.curve_to(crest + 180, lvl - hgt*0.25, crest + 260, lvl - 10, crest + 340, lvl)
        ctx.line_to(crest + 340, H); ctx.close_path()
        ctx.set_source_rgb(0.12, 0.2, 0.72); ctx.fill_preserve(); ctx.set_source_rgb(*BL); ctx.set_line_width(22); ctx.stroke()
        for i in range(8):  # espuma
            ctx.arc(crest + 120 + i*14, lvl - hgt*0.72 + math.sin(i + t*9)*14, 14 - i, 0, 2*math.pi); ctx.set_source_rgb(*BL); ctx.fill()
    # grietas en el terremoto
    if t > 39.58:
        kc = eo(lin(t, 39.58, 40.2))
        ctx.set_line_width(10); ctx.set_source_rgb(*LI); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        for sx, pts in ((260, [(0, 0), (40, 60), (10, 120), (60, 190), (30, 260)]), (520, [(0, 0), (-30, 70), (20, 140), (-10, 220)])):
            ctx.move_to(sx, gy + 30)
            for j, (dx, dy) in enumerate(pts[1:]):
                if j/len(pts) <= kc: ctx.line_to(sx + dx, gy + 30 + dy)
            ctx.stroke()
    texto(ctx, "LOS OCÉANOS", W/2, 300, 130, BL, t, 35.68, salida=37.5)
    texto(ctx, "SE SALEN DE SU LUGAR", W/2, 450, 110, LI, t, 36.3, salida=37.5, contorno=NO)
    texto(ctx, "OLAS GIGANTES", W/2, 340, 170, BL, t, 37.58, salida=39.5, contorno=NO)
    texto(ctx, "Y TERREMOTOS", W/2, 340, 170, LI, t, 39.58, contorno=NO, rot=0.03)
    texto(ctx, "EN TODO EL PLANETA", W/2, 520, 90, BL, t, 40.2)

def cam5(t):
    return 1.0 + 0.06*eio(lin(t, 35.4, 41.5)), W/2, 980, 0

# escena 7: ¿sobreviviría alguien?
def esc6(ctx, t):  # 41.5–50.2
    texto(ctx, "¿SOBREVIVIRÍA", W/2, 560, 150, BL, t, 41.86, salida=44.4)
    texto(ctx, "ALGUIEN?", W/2, 740, 190, LI, t, 42.3, salida=44.4, contorno=NO)
    texto(ctx, "CASI NADIE.", W/2, 1050, 170, BL, t, 43.52, salida=44.4, contorno=NO, rot=-0.03)
    if t >= 44.4:
        R = 400; cx, cy = W/2, 1100
        k = back(lin(t, 44.4, 44.9), 1.3)
        halo(ctx, cx, cy, R*k, AZ, 0.5)
        paint_surf(ctx, tierra_surface(900, giro=-20 + (t - 44.4)*6, inclinacion=0.0, vista_lat=62.0), cx, cy, (2*R)/900*1.064*k)
        # polo norte marcado
        py = cy - R*0.82*k
        a = clamp(lin(t, 45.2, 45.6))
        ctx.save(); ctx.translate(cx, py); ctx.scale(1, 0.45)
        for i in range(3):
            rr = 60 + ((t*90 + i*40) % 120)
            ctx.arc(0, 0, rr, 0, 2*math.pi); ctx.set_source_rgba(*LI, a*(1 - (rr - 60)/120)); ctx.set_line_width(8); ctx.stroke()
        ctx.restore()
        texto(ctx, "CERCA DE LOS POLOS", W/2, 330, 110, LI, t, 45.2, contorno=NO, salida=47.2)
        texto(ctx, "AGUANTÁS EL GOLPE…", W/2, 470, 90, BL, t, 45.9, salida=47.2)
        keys = [(44.6, REPOSO, 'curioso'), (46.0, CINTURA, 'feliz_abierto'), (47.4, MIEDO, 'miedo')]
        if t > 44.7:
            draw_pj(ctx, cx, py + 14, 0.42*back(lin(t, 44.7, 45.0)), keys, t, viento=30 if t > 47.4 else 0, sombra=False)
        # tormenta
        if t > 47.32:
            kk = eo(lin(t, 47.32, 48.3))
            for i, (x, y, s) in enumerate(((180, 760, 1.6), (520, 690, 2.0), (880, 760, 1.6), (330, 860, 1.2), (760, 870, 1.3))):
                nube(ctx, mix(x - 900 if i % 2 else x + 900, x, kk) + math.sin(t*2 + i)*12, y, s, a=0.95)
            fl = (math.sin(t*23) > 0.93)
            if fl: rayo(ctx, 600, 820, 1.3, 1.0)
            if (math.sin(t*17 + 1) > 0.95): rayo(ctx, 300, 860, 1.0, 1.0)
            lineas_vel(ctx, t, 16, 0.35, y0=600, y1=1500, seed=21)
            texto(ctx, "…Y DESPUÉS", W/2, 330, 120, BL, t, 47.32)
            texto(ctx, "TODO LO DEMÁS", W/2, 480, 150, LI, t, 48.3, contorno=NO)

def cam6(t):
    sh = math.sin(t*37)*6*lin(t, 47.3, 47.6)
    return 1.0 + 0.08*eo(lin(t, 43.5, 44.0)) - 0.08*eo(lin(t, 44.3, 44.9)) + 0.04*eio(lin(t, 45, 50)), W/2 + sh, 960, 0

# escena 8: Tierra quieta
def esc7(ctx, t):  # 50.2–61.8
    R = 420; cx, cy = W/2, 1120
    morph = eio(lin(t, 56.4, 60.2))
    k = back(lin(t, 50.2, 50.7), 1.3)
    s = tierra_surface(900, giro=30.0 + (t - 50.2)*1.5, dia_noche=True, sol=(1, 0.1, 0.25), morph=morph)
    halo(ctx, cx, cy, R*k, AZ, 0.5)
    paint_surf(ctx, s, cx, cy, (2*R)/900*1.064*k)
    sol(ctx, 930, 800, 60*back(lin(t, 53.78, 54.2)), t) if t > 53.78 else None
    if t > 55.02: luna(ctx, 150, 800, 60*back(lin(t, 55.02, 55.4)))
    texto(ctx, "Y SI SE QUEDARA QUIETA", W/2, 300, 96, BL, t, 50.56, salida=51.8)
    texto(ctx, "1 DÍA", W/2, 330, 170, BL, t, 51.9, salida=56.2, contorno=NO)
    texto(ctx, "= 1 AÑO", W/2, 500, 190, LI, t, 52.6, salida=56.2, contorno=NO)
    texto(ctx, "6 MESES DE SOL", 800, 700, 60, LI, t, 53.78, salida=56.2)
    texto(ctx, "6 DE NOCHE", 270, 700, 60, BL, t, 55.02, salida=56.2)
    texto(ctx, "EL AGUA SE VA", W/2, 300, 110, BL, t, 56.4, salida=58.2)
    texto(ctx, "A LOS POLOS", W/2, 440, 150, LI, t, 56.9, salida=58.2, contorno=NO)
    texto(ctx, "Y EN EL ECUADOR…", W/2, 300, 100, BL, t, 58.32, salida=61.6)
    texto(ctx, "UN SUPERCONTINENTE", W/2, 450, 130, LI, t, 59.24, salida=61.6, contorno=NO, rot=-0.03)

def cam7(t):
    return 1.0 + 0.07*eio(lin(t, 50.2, 61.8)), W/2, 980, 0

# escena 9: tranqui
def esc8(ctx, t):  # 61.8–69.8
    texto(ctx, "TRANQUI", W/2, 330, 230, LI, t, 62.24, contorno=NO, salida=64.9)
    texto(ctx, "NADA PUEDE FRENARLA ASÍ", W/2, 520, 84, BL, t, 62.94, salida=64.9)
    k = back(lin(t, 61.9, 62.3))
    paint_surf(ctx, tierra_surface(520, giro=t*30), 780, 1180, 0.8*k)
    keys = [(61.9, CINTURA, 'risa'), (64.96, RASCA, 'piensa'), (67.28, BRAZOS_ABIERTOS, 'feliz_abierto')]
    draw_pj(ctx, 330, 1580, 1.1*k, keys, t)
    if t > 64.96:
        kc = back(lin(t, 64.96, 65.4))
        reloj(ctx, 800, 820, 100*kc, t)
        texto(ctx, "PERO FRENA SOLITA…", W/2, 330, 110, BL, t, 64.96, salida=69.6)
    if t > 67.28:
        texto(ctx, "1,7 MS", W/2, 520, 240, LI, t, 67.28, contorno=NO, salida=69.6)
        texto(ctx, "POR SIGLO", W/2, 700, 110, BL, t, 67.8, salida=69.6)

def cam8(t):
    return 1.0 + 0.05*eio(lin(t, 61.8, 69.8)), W/2, 960, 0

# escena 10: cierre
_logo = None
def esc9(ctx, t):  # 69.8–fin
    global _logo
    if _logo is None:
        _logo = surf_from_rgba(np.asarray(Image.open('/mnt/user-data/uploads/Desktop/TE TIRO UNA DUDA/01_Branding/Logos/png/ttud-logo-principal-color-transparente.png').convert('RGBA')))
    texto(ctx, "AHORA TE TOCA A VOS", W/2, 330, 110, BL, t, 70.18)
    k = back(lin(t, 71.42, 71.8))
    if k > 0:
        pill(ctx, W/2, 520, 760*k, 150*k, LI)
        texto(ctx, "TIRAME UNA DUDA ↓", W/2, 520, 96, NO, t, 71.5, sombra=False)
    kl = back(lin(t, 72.4, 72.9))
    if kl > 0:
        sc = 560 / _logo.get_width()
        paint_surf(ctx, _logo, W/2, 820, sc*kl)
    keys = [(69.8, REPOSO, 'feliz_abierto'), (70.2, SALUDA, 'feliz_abierto'), (70.6, SALUDA2, 'risa'), (71.0, SALUDA, 'feliz_abierto'),
            (71.4, SALUDA2, 'feliz_abierto'), (71.8, SALUDA, 'risa')]
    draw_pj(ctx, W/2, 1600, 1.15*back(lin(t, 69.85, 70.2)), keys, t)

def cam9(t):
    return 1.0 + 0.04*eio(lin(t, 69.8, DUR)), W/2, 960, 0

def _eventos_texto():
    src = open(__file__, encoding='utf-8').read()
    ev = []
    for mm in re.finditer(r'texto\(ctx, f?"[^"]*", ([^,]+), ([^,]+), (\d+), [^,]+, t, ([\d.]+)', src):
        try:
            x = eval(mm.group(1), {'W': W}); y = eval(mm.group(2), {'W': W}); size = int(mm.group(3)); t0 = float(mm.group(4))
        except Exception:
            continue
        if size >= 90: ev.append((t0, x, y, size))
    return sorted(ev)
EVENTOS = _eventos_texto()

def cam_extra(t):
    """Zoom de cámara hacia cada texto que entra + deriva constante tipo cámara en mano."""
    z, dx, dy, r = 1.0, 0.0, 0.0, 0.0
    for i, (t0, x, y, size) in enumerate(EVENTOS):
        d = t - t0
        if -0.05 < d < 2.2:
            p = eo(clamp(d/0.28)) * (1 - eio(clamp((d - 0.5)/1.6)))
            fuerza = 0.10 + 0.08*min(1, (size - 90)/140)
            z += fuerza*p
            dx += (x - W/2)*0.45*p; dy += (y - 960)*0.40*p
            r += (0.018 if i % 2 else -0.018)*p
    dx += math.sin(t*0.9)*10 + math.sin(t*2.3)*4; dy += math.cos(t*0.7)*12 + math.sin(t*1.9)*4
    r += math.sin(t*0.5)*0.006
    return z, dx, dy, r

ESC = [(0.0, 4.9, esc1, cam1), (4.9, 20.8, esc2, cam2), (20.8, 26.0, esc3, cam3), (26.0, 35.4, esc4, cam4),
       (35.4, 41.5, esc5, cam5), (41.5, 50.2, esc6, cam6), (50.2, 61.8, esc7, cam7), (61.8, 69.8, esc8, cam8), (69.8, DUR + 1, esc9, cam9)]

IMPACTOS = [(FRENO, 34, 0.9), (16.64, 12, 0.4), (23.46, 14, 0.6), (39.58, 26, 1.4), (43.52, 10, 0.3), (37.9, 10, 1.0)]
def sacudon(t):
    dx = dy = 0.0
    for t0, amp, dur in IMPACTOS:
        d = t - t0
        if 0 <= d < dur:
            e = amp * (1 - d/dur)**2
            dx += e*math.sin(d*61); dy += e*math.cos(d*47)
    return dx, dy

FONDOS = {5: NOCHE}
def render_escena(ctx, idx, t, alpha=1.0, extra_z=1.0):
    t0, t1, fn, cam = ESC[idx]
    z, cx, cy, r = cam(t)
    ez, edx, edy, er = cam_extra(t)
    z *= extra_z * ez; cx += edx; cy += edy; r += er
    ctx.push_group()
    fondo(ctx, t, FONDOS.get(idx, AZ))
    ctx.save(); ctx.translate(W/2, H/2); ctx.rotate(r); ctx.scale(z, z); ctx.translate(-cx, -cy)
    fn(ctx, t); ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(alpha)

TR = 0.22  # transición (s)
def frame(t):
    surf = cairo.ImageSurface(cairo.FORMAT_RGB24, W, H); ctx = cairo.Context(surf)
    dx, dy = sacudon(t)
    ctx.translate(dx, dy)
    cur = max(i for i, e in enumerate(ESC) if e[0] <= t)
    t0 = ESC[cur][0]
    if cur > 0 and t < t0 + TR:
        k = lin(t, t0, t0 + TR)
        render_escena(ctx, cur - 1, t, 1.0, 1 + 0.25*eio(k))
        render_escena(ctx, cur, t, eio(k), 1.18 - 0.18*eo(k))
    else:
        render_escena(ctx, cur, t)
    if 15.95 < t < 16.25:  # destello del frenazo
        ctx.set_source_rgba(1, 1, 1, 0.75*(1 - lin(t, 15.95, 16.25))); ctx.paint()
    ctx.identity_matrix()
    viñeta(ctx)
    grano(ctx, int(t*FPS))
    # barra de progreso
    ctx.rectangle(0, 0, W*t/DUR, 10); ctx.set_source_rgb(*LI); ctx.fill()
    buf = np.frombuffer(surf.get_data(), np.uint8).reshape(H, W, 4)
    return buf[..., [2, 1, 0]]

def render(path, f0, f1):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-pix_fmt', 'yuv420p', path], stdin=subprocess.PIPE)
    for f in range(f0, f1):
        p.stdin.write(np.ascontiguousarray(frame(f / FPS)).tobytes())
    p.stdin.close(); p.wait()

if __name__ == '__main__':
    if sys.argv[1] == 'stills':
        from PIL import Image
        ts = [float(x) for x in sys.argv[3].split(',')]
        ims = [Image.fromarray(frame(t)).resize((270, 480)) for t in ts]
        cols = 8; rows = (len(ims) + cols - 1)//cols
        sheet = Image.new('RGB', (270*cols, 480*rows))
        for i, im in enumerate(ims): sheet.paste(im, ((i % cols)*270, (i//cols)*480))
        sheet.save(sys.argv[2])
    else:
        render(sys.argv[2], int(sys.argv[3]), int(sys.argv[4]))
