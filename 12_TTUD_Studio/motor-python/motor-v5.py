"""TTUD · motor de render del Short 01 (1080x1920, 30 fps).
Dibuja cada cuadro con cairo: fondo vivo, Tierra 3D (tierra.py), personaje (personaje.py),
tipografía cinética Anton, subtítulos con palabra activa, cámara y sacudones."""
import math, subprocess, hashlib, os, sys, io
import numpy as np, cairocffi as cairo
from PIL import Image
import tierra, personaje as PJ

W, H, FPS = 1080, 1920, 30
AZ = (0x23/255, 0x40/255, 1.0); LI = (0xC6/255, 0xF4/255, 0x32/255); NO = (0x0A/255, 0x0F/255, 0x3D/255)
BL = (1, 1, 1); NOCHE = (0x14/255, 0x1C/255, 0x6E/255)

# ---------- utilidades ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def lin(t, t0, t1): return clamp((t - t0) / (t1 - t0)) if t1 > t0 else float(t >= t1)
def eo(x): return 1 - (1 - x) ** 3                      # ease out cúbico
def eio(x): return x*x*(3-2*x)                           # smoothstep
def back(x, s=1.9): x -= 1; return 1 + x*x*((s+1)*x + s)  # ease out con rebote
def elastic(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 2 ** (-9*x) * math.sin((x*10 - 0.75) * (2*math.pi/3)) + 1
def mix(a, b, k): return a + (b - a) * k

def surf_from_rgba(arr):
    """numpy RGBA (no premultiplicado) -> cairo ImageSurface."""
    a = arr[..., 3:4].astype(np.float32) / 255.0
    bgra = np.empty_like(arr)
    bgra[..., 0] = (arr[..., 2] * a[..., 0]).astype(np.uint8)
    bgra[..., 1] = (arr[..., 1] * a[..., 0]).astype(np.uint8)
    bgra[..., 2] = (arr[..., 0] * a[..., 0]).astype(np.uint8)
    bgra[..., 3] = arr[..., 3]
    bgra = np.ascontiguousarray(bgra)
    h, w = bgra.shape[:2]
    s = cairo.ImageSurface.create_for_data(memoryview(bgra.reshape(-1)), cairo.FORMAT_ARGB32, w, h, w*4)
    s._keep = bgra
    return s

def paint_surf(ctx, s, x, y, scale=1.0, alpha=1.0, rot=0.0, anchor=(0.5, 0.5)):
    if abs(scale) < 1e-3 or alpha <= 0: return
    w, h = s.get_width(), s.get_height()
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(scale, scale)
    ctx.translate(-w*anchor[0], -h*anchor[1])
    ctx.set_source_surface(s, 0, 0); ctx.get_source().set_filter(cairo.FILTER_GOOD)
    ctx.paint_with_alpha(alpha); ctx.restore()


# ---------- silueta adulta (reemplaza al personaje infantil) ----------
SIL = '#080B26'; RIM = '#C6F432'
def _ik(sx, sy, tx, ty, l1, l2, modo):
    dx, dy = tx - sx, ty - sy; d = max(1e-3, min(math.hypot(dx, dy), l1 + l2 - 0.5))
    a = (l1*l1 - l2*l2 + d*d)/(2*d); h = math.sqrt(max(0, l1*l1 - a*a))
    L = math.hypot(dx, dy); ux, uy = dx/L, dy/L; mx, my = sx + ux*a, sy + uy*a
    c1 = (mx - uy*h, my + ux*h); c2 = (mx + uy*h, my - ux*h)
    if modo in (True, False): e = max((c1, c2), key=lambda c: c[1]) if modo else min((c1, c2), key=lambda c: c[1])
    else: e = max((c1, c2), key=lambda c: c[0]*modo)
    k = l2/max(1e-3, math.hypot(tx - e[0], ty - e[1]))
    return e, (e[0] + (tx - e[0])*k, e[1] + (ty - e[1])*k)

def silueta_svg(pose):
    """Figura humana adulta simple (silueta). Piernas con muslo/pantorrilla, pies con talón y punta,
    torso con hombros y cintura, manos ovaladas, cabeza con mandíbula."""
    p = dict(bi=(10, -10), bd=(10, -10), pi=(-5, 2), pd=(5, -2)); p.update(pose or {})
    g = []
    def seg(x0, y0, x1, y1, w0, w1):
        # segmento con grosor variable (trapecio con puntas redondeadas)
        ang = math.atan2(y1 - y0, x1 - x0); nx, ny = -math.sin(ang), math.cos(ang)
        pts = [(x0 + nx*w0/2, y0 + ny*w0/2), (x1 + nx*w1/2, y1 + ny*w1/2), (x1 - nx*w1/2, y1 - ny*w1/2), (x0 - nx*w0/2, y0 - ny*w0/2)]
        g.append('<path d="M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + f' Z" fill="{SIL}"/>')
        g.append(f'<circle cx="{x0:.1f}" cy="{y0:.1f}" r="{w0/2:.1f}" fill="{SIL}"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="{w1/2:.1f}" fill="{SIL}"/>')
    def pie(x, y, ang, d):
        # pie: talón detrás del tobillo, punta hacia d (-1 izq / 1 der); ang = inclinación de la pierna
        g.append(f'<g transform="translate({x:.1f},{y:.1f}) rotate({-ang*0.4:.1f}) scale({d},1)">'
                 f'<path d="M-14,-14 Q-22,-14 -22,0 L-22,8 Q-22,14 -14,14 L40,14 Q54,14 54,4 Q54,-6 36,-10 L8,-16 Z" fill="{SIL}"/></g>')
    # piernas (ángulos de pantalla; positivo = hacia la derecha)
    for lado, key in ((-1, 'pi'), (1, 'pd')):
        a1, a2 = p[key]; sx, sy = lado*24, -238
        r1 = math.radians(a1); kx, ky = sx + math.sin(r1)*120, sy + math.cos(r1)*120
        r2 = math.radians(a1 + a2); fx, fy = kx + math.sin(r2)*108, ky + math.cos(r2)*108
        seg(sx, sy, kx, ky, 58, 42); seg(kx, ky, fx, fy, 42, 28)
        d = p.get('mira', 0) or lado
        pie(fx, fy - 2, a1 + a2, d)
    # torso: hombros, pecho, cintura, cadera
    g.append(f'<path d="M-30,-452 Q0,-458 30,-452 Q62,-446 74,-424 Q82,-404 72,-386 L58,-320 Q52,-286 46,-262 '
             f'Q50,-236 40,-222 L-40,-222 Q-50,-236 -46,-262 Q-52,-286 -58,-320 L-72,-386 Q-82,-404 -74,-424 Q-62,-446 -30,-452 Z" fill="{SIL}"/>')
    # cuello y cabeza con mandíbula
    g.append(f'<path d="M-14,-470 L14,-470 L16,-444 L-16,-444 Z" fill="{SIL}"/>')
    g.append(f'<path d="M0,-572 C34,-572 46,-546 46,-522 C46,-498 36,-482 22,-474 C12,-468 -12,-468 -22,-474 '
             f'C-36,-482 -46,-498 -46,-522 C-46,-546 -34,-572 0,-572 Z" fill="{SIL}"/>')
    # brazos
    for lado, key in ((-1, 'bi'), (1, 'bd')):
        sx, sy = lado*60, -428
        if 'ik_' + key in p:
            tx, ty, mo = p['ik_' + key]
            (ex, ey), (hx, hy) = _ik(sx, sy, tx*0.75, ty*1.09, 90, 84, mo)
        else:
            a1, a2 = p[key]; a1 *= lado; a2 *= lado
            r1 = math.radians(a1); ex, ey = sx + math.sin(r1)*90, sy + math.cos(r1)*90
            r2 = math.radians(a1 + a2); hx, hy = ex + math.sin(r2)*84, ey + math.cos(r2)*84
        seg(sx, sy, ex, ey, 40, 30); seg(ex, ey, hx, hy, 30, 24)
        ang = math.degrees(math.atan2(hy - ey, hx - ex))
        g.append(f'<ellipse cx="{hx + math.cos(math.radians(ang))*12:.1f}" cy="{hy + math.sin(math.radians(ang))*12:.1f}" rx="20" ry="13" '
                 f'transform="rotate({ang:.1f},{hx + math.cos(math.radians(ang))*12:.1f},{hy + math.sin(math.radians(ang))*12:.1f})" fill="{SIL}"/>')
    return '<g>' + ''.join(g) + '</g>'

# ---------- personaje ----------
_pj_cache = {}
SOMBRA = True   # personaje como silueta (pedido de Juan: menos infantil)
PJ_RES = 1.35   # resolución del raster del personaje (px por unidad)
def pj_surface(pose=None, expr='normal', mirar=(0, 0), viento=0):
    key = repr((sorted((pose or {}).items()), '' if SOMBRA else expr, mirar, round(viento)))
    if key in _pj_cache: return _pj_cache[key]
    vb_w, vb_h = 900, 1000   # caja en unidades del personaje; pies en (450, 900)
    cuerpo = (f'<g transform="translate(450,900)">{silueta_svg(pose)}</g>' if SOMBRA else
              PJ.personaje(450, 900, 1.0, pose=pose, expr=expr, mirar=mirar, viento=viento, sombra=False))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(vb_w*PJ_RES)}" height="{int(vb_h*PJ_RES)}" '
           f'viewBox="0 0 {vb_w} {vb_h}">{cuerpo}</svg>')
    png = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True).stdout
    arr = np.asarray(Image.open(io.BytesIO(png)).convert('RGBA'))
    if SOMBRA:
        import cv2
        a = arr[..., 3].astype(np.float32) / 255.0
        h_, w_ = a.shape
        M = np.float32([[1, 0, 7], [0, 1, 7]])
        sh = cv2.warpAffine(a, M, (w_, h_))
        rim = np.clip(a - sh, 0, 1)                      # borde iluminado arriba-izquierda
        rim = cv2.GaussianBlur(rim, (0, 0), 1.2)
        halo = cv2.GaussianBlur(cv2.dilate(arr[..., 3], np.ones((5, 5), np.uint8)), (0, 0), 5).astype(np.float32)/255.0
        out = np.zeros_like(arr)
        base = np.array([8, 11, 38], np.float32); lima = np.array([198, 244, 50], np.float32)
        col = base[None, None, :]*(1 - rim[..., None]) + lima[None, None, :]*rim[..., None]
        glow_a = np.clip(halo*0.35 - a, 0, 1)
        col = col*a[..., None] + lima[None, None, :]*(1 - a[..., None])
        out[..., :3] = np.clip(col, 0, 255).astype(np.uint8)
        out[..., 3] = (np.clip(a + glow_a, 0, 1)*255).astype(np.uint8)
        arr = out
    s = surf_from_rgba(arr)
    if len(_pj_cache) > 40: _pj_cache.clear()
    _pj_cache[key] = s
    return s

def interp_pose(keys, t):
    """keys: lista de (t, pose_dict, expr). Interpola números de las tuplas; expr salta al llegar."""
    if t <= keys[0][0]: return dict(keys[0][1]), keys[0][2]
    for (t0, p0, e0), (t1, p1, e1) in zip(keys, keys[1:]):
        if t0 <= t <= t1:
            k = eio(lin(t, t0, t0 + min(0.35, t1 - t0)))
            out = {}
            for kk in set(p0) | set(p1):
                a, b = p0.get(kk), p1.get(kk)
                if isinstance(a, tuple) and isinstance(b, tuple) and len(a) == len(b) and all(isinstance(v, (int, float)) and not isinstance(v, bool) for v in a + b):
                    out[kk] = tuple(round(mix(x, y, k), 0) for x, y in zip(a, b))
                else:
                    out[kk] = b if (k > 0.5 and b is not None) else (a if a is not None else b)
            return out, (e1 if k > 0.3 else e0)
    return dict(keys[-1][1]), keys[-1][2]

def draw_pj(ctx, x, y, esc, keys, t, rot=0.0, mirar=(0, 0), viento=0, alpha=1.0, sombra=True, altura=0.0):
    if esc < 1e-3: return
    pose, expr = interp_pose(keys, t)
    if sombra:
        k = clamp(1 - altura / 400)
        ctx.save(); ctx.translate(x, y + altura); ctx.scale(1, 0.16)
        ctx.arc(0, 0, 80 * esc * (0.5 + 0.5*k), 0, 2*math.pi); ctx.set_source_rgba(*NO, 0.28 * k * alpha); ctx.fill(); ctx.restore()
    s = pj_surface(pose, expr, mirar, viento)
    paint_surf(ctx, s, x, y, esc / PJ_RES, alpha, rot, anchor=(450/900, 900/1000))

# ---------- tierra ----------
_t_cache = {}
def tierra_surface(S, **kw):
    key = (S, tuple(sorted((k, round(v, 2) if isinstance(v, float) else v) for k, v in kw.items())))
    if key in _t_cache: return _t_cache[key]
    s = surf_from_rgba(tierra.render(S, **kw))
    if len(_t_cache) > 30: _t_cache.clear()
    _t_cache[key] = s
    return s

# ---------- texto ----------
def font(ctx, size, fam='Anton', bold=False):
    ctx.select_font_face(fam, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    ctx.set_font_size(size)

def texto(ctx, txt, x, y, size, color=BL, t=1.0, t0=0.0, dur=0.35, fam='Anton', anchor=0.5,
          sombra=True, rot=0.0, salida=None, alpha=1.0, contorno=None, maxw=840):
    """Texto con pop de entrada (escala con rebote) y salida opcional (t_salida)."""
    if t < t0: return
    k = back(lin(t, t0, t0 + dur)); a = clamp(lin(t, t0, t0 + dur*0.5)) * alpha
    if abs(k) < 1e-3: return
    if salida is not None:
        ko = lin(t, salida, salida + 0.22); a *= 1 - ko; k *= 1 + 0.25*ko
    if a <= 0: return
    font(ctx, size, fam, bold=(fam != 'Anton'))
    ext = ctx.text_extents(txt)
    sc = min(1.0, maxw / max(1, ext[2]))
    fl = t - t0 - dur
    if fl > 0:
        y += math.sin(fl*2.2 + x*0.01)*5; rot += math.sin(fl*1.6 + y*0.01)*0.012; k *= 1 + 0.015*math.sin(fl*2.8)
    ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k*sc, k*sc)
    tx = -ext[2]*anchor - ext[0]; ty = -ext[3]/2 - ext[1]
    if color == LI and size >= 110:
        ctx.save(); ctx.identity_matrix(); ctx.restore()
        g = cairo.RadialGradient(0, 0, 0, 0, 0, ext[2]*0.6)
        g.add_color_stop_rgba(0, *LI, 0.22*a); g.add_color_stop_rgba(1, *LI, 0)
        ctx.save(); ctx.scale(1, 0.45); ctx.arc(0, 0, ext[2]*0.6, 0, 2*math.pi); ctx.set_source(g); ctx.fill(); ctx.restore()
    if sombra:
        ctx.move_to(tx + size*0.04, ty + size*0.06); ctx.text_path(txt); ctx.set_source_rgba(*NO, 0.45*a); ctx.fill()
    if contorno:
        ctx.move_to(tx, ty); ctx.text_path(txt); ctx.set_line_width(size*0.08); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.set_source_rgba(*contorno, a); ctx.stroke()
    ctx.move_to(tx, ty); ctx.text_path(txt); ctx.set_source_rgba(*color, a); ctx.fill()
    ctx.restore()

def pill(ctx, x, y, w, h, color, alpha=1.0):
    r = h/2; ctx.new_sub_path()
    ctx.arc(x - w/2 + r, y, r, math.pi/2, 3*math.pi/2); ctx.arc(x + w/2 - r, y, r, -math.pi/2, math.pi/2); ctx.close_path()
    ctx.set_source_rgba(*color, alpha); ctx.fill()

# ---------- fondo (estética nocturna con suspenso) ----------
_bg = {}
FONDO_OSCURO = (0x07/255, 0x0A/255, 0x26/255)
def fondo(ctx, t, color=AZ, puntos=True, glow=True, foco=(0.5, 0.42)):
    key = (color, foco)
    if key not in _bg:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W*foco[0])/W)**2 + ((y - H*foco[1])/H*0.9)**2)
        g = np.clip(1 - d*1.9, 0, 1)**1.8
        base = np.array(FONDO_OSCURO, np.float32)*255
        luz = np.array(color, np.float32)*255*0.62
        img = base*(1-g[..., None]) + luz*g[..., None]
        arr = np.dstack([img.astype(np.uint8), np.full((H, W), 255, np.uint8)])
        _bg[key] = surf_from_rgba(arr)
    ctx.set_source_surface(_bg[key], 0, 0); ctx.paint()
    if puntos:  # estrellas que titilan + polvo que flota
        rng = np.random.default_rng(7)
        xs = rng.uniform(0, W, 140); ys = rng.uniform(0, H, 140); ph = rng.uniform(0, 6.28, 140); rs = rng.uniform(1.2, 3.2, 140)
        for i in range(140):
            a = 0.18 + 0.3*(0.5 + 0.5*math.sin(t*1.7 + ph[i]))
            ctx.arc(xs[i], (ys[i] - t*6*rs[i]) % H, rs[i], 0, 2*math.pi); ctx.set_source_rgba(1, 1, 1, a*0.55); ctx.fill()

_vig = None
def viñeta(ctx):
    global _vig
    if _vig is None:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32)
        d = np.sqrt(((x - W/2)/W)**2 + ((y - H/2)/H*0.8)**2)
        a = np.clip((d - 0.28)*1.9, 0, 1)**1.5 * 0.78
        arr = np.zeros((H, W, 4), np.uint8); arr[..., :3] = (4, 6, 22); arr[..., 3] = (a*255).astype(np.uint8)
        _vig = surf_from_rgba(arr)
    ctx.set_source_surface(_vig, 0, 0); ctx.paint()

_grano = None
def grano(ctx, f):
    global _grano
    if _grano is None:
        rng = np.random.default_rng(3); _grano = []
        for i in range(6):
            n = rng.integers(0, 255, (H//3, W//3), dtype=np.uint8)
            arr = np.dstack([n, n, n, np.full_like(n, 8)])
            _grano.append(surf_from_rgba(arr))
    ctx.save(); ctx.scale(3, 3); ctx.set_source_surface(_grano[f % 6], 0, 0); ctx.get_source().set_filter(cairo.FILTER_FAST); ctx.paint(); ctx.restore()

def halo(ctx, x, y, r, color=AZ, a=0.6):
    g = cairo.RadialGradient(x, y, r*0.85, x, y, r*1.35)
    g.add_color_stop_rgba(0, *color, a); g.add_color_stop_rgba(1, *color, 0)
    ctx.arc(x, y, r*1.35, 0, 2*math.pi); ctx.set_source(g); ctx.fill()

def brillo_texto(ctx, x, y, w, h, color=LI, a=0.35):
    g = cairo.RadialGradient(x, y, 0, x, y, max(w, h)*0.6)
    g.add_color_stop_rgba(0, *color, a); g.add_color_stop_rgba(1, *color, 0)
    ctx.save(); ctx.translate(x, y); ctx.scale(1, h/max(w, 1)*1.4); ctx.arc(0, 0, w*0.6, 0, 2*math.pi); ctx.restore()
    ctx.set_source(g); ctx.fill()

def lineas_vel(ctx, t, n=14, alpha=0.6, y0=0, y1=H, vel=2600, seed=1, color=BL, grosor=8):
    rng = np.random.default_rng(seed)
    ys = rng.uniform(y0, y1, n); ls = rng.uniform(120, 420, n); ph = rng.uniform(0, 1, n); sp = rng.uniform(0.7, 1.3, n)
    ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for i in range(n):
        x = ((t*vel*sp[i] + ph[i]*(W + 600)) % (W + 600)) - 300
        ctx.move_to(x, ys[i]); ctx.line_to(x - ls[i], ys[i])
        ctx.set_line_width(grosor * (0.6 + 0.4*sp[i])); ctx.set_source_rgba(*color, alpha*(0.5 + 0.5*sp[i])); ctx.stroke()
