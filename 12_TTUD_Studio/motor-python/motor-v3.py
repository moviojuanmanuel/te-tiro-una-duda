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

# ---------- personaje ----------
_pj_cache = {}
PJ_RES = 1.35   # resolución del raster del personaje (px por unidad)
def pj_surface(pose=None, expr='normal', mirar=(0, 0), viento=0):
    key = repr((sorted((pose or {}).items()), expr, mirar, round(viento)))
    if key in _pj_cache: return _pj_cache[key]
    vb_w, vb_h = 900, 1000   # caja en unidades del personaje; pies en (450, 900)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{int(vb_w*PJ_RES)}" height="{int(vb_h*PJ_RES)}" '
           f'viewBox="0 0 {vb_w} {vb_h}">{PJ.personaje(450, 900, 1.0, pose=pose, expr=expr, mirar=mirar, viento=viento, sombra=False)}</svg>')
    png = subprocess.run(['rsvg-convert'], input=svg.encode(), capture_output=True).stdout
    arr = np.asarray(Image.open(io.BytesIO(png)).convert('RGBA'))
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
