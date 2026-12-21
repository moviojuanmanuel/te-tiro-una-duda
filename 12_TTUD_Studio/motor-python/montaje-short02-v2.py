# TTUD · Short 02 «¿Y si el Sol se apagara de golpe?» — montaje final (cloud)
# Uso: python3 short02.py full OUT.mp4 | still t1 t2 ...
import cv2, numpy as np, subprocess, sys, os, math, functools
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1080, 1920, 30
DUR = 74.5
N = int(round(DUR * FPS))
WD = '/tmp/ttd/work/'
ESC = '/tmp/ttd/esc/'            # escenas 3D (mp4 1080x1920 30fps)
CL = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/Videos/short02/'
LIMA = (198, 244, 50); BLANCO = (255, 255, 255); AZUL = (35, 64, 255); NOCHE = (10, 15, 61)
ROJO = (255, 92, 72)

def smooth(x):
    x = min(max(x, 0.0), 1.0); return x * x * (3 - 2 * x)
def ease_out(x):
    x = min(max(x, 0.0), 1.0); return 1 - (1 - x) ** 3
def back_out(x, s=1.7):
    x = min(max(x, 0.0), 1.0); x -= 1; return x * x * ((s + 1) * x + s) + 1

# ---------------------------------------------------------------- fuentes de video
class Reader:
    """Lee un video en orden; devuelve el cuadro del instante pedido (seg)."""
    def __init__(self, path):
        self.cap = cv2.VideoCapture(path); self.fps = self.cap.get(cv2.CAP_PROP_FPS) or 30
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT)); self.idx = -1; self.cur = None; self.path = path
    def at(self, sec):
        k = max(0, min(self.n - 1, int(round(sec * self.fps))))
        if k < self.idx:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.idx = k - 1
        elif k - self.idx > 90:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, k); self.idx = k - 1
        while self.idx < k:
            ok, f = self.cap.read()
            if not ok: break
            self.idx += 1; self.cur = f
        return self.cur

class RevReader:
    """Para reproducir al revés: guarda los cuadros comprimidos en memoria."""
    def __init__(self, path):
        cap = cv2.VideoCapture(path); self.fps = cap.get(cv2.CAP_PROP_FPS) or 30; self.fr = []
        while True:
            ok, f = cap.read()
            if not ok: break
            self.fr.append(cv2.imencode('.jpg', f, [cv2.IMWRITE_JPEG_QUALITY, 95])[1])
        self.n = len(self.fr)
    @functools.lru_cache(maxsize=4)
    def _dec(self, k): return cv2.imdecode(self.fr[k], cv2.IMREAD_COLOR)
    def at(self, sec):
        k = max(0, min(self.n - 1, int(round(sec * self.fps)))); return self._dec(k)

_readers = {}
def reader(path, rev=False):
    key = (path, rev)
    if key not in _readers: _readers[key] = RevReader(path) if rev else Reader(path)
    return _readers[key]

def cover(img, scale=1.0, cx=0.5, cy=0.5, rot=0.0):
    """Encuadra img en 1080x1920 (cover), con zoom extra, centro y rotación."""
    h, w = img.shape[:2]
    s = max(W / w, H / h) * scale
    px, py = cx * w, cy * h
    # que el recorte no se salga
    half_w, half_h = W / (2 * s), H / (2 * s)
    px = min(max(px, half_w), w - half_w); py = min(max(py, half_h), h - half_h)
    M = cv2.getRotationMatrix2D((px, py), rot, s)
    M[0, 2] += W / 2 - px; M[1, 2] += H / 2 - py
    interp = cv2.INTER_AREA if s < 1 else cv2.INTER_LINEAR
    return cv2.warpAffine(img, M, (W, H), flags=interp, borderMode=cv2.BORDER_REFLECT)

# ---------------------------------------------------------------- color
def lut_curve(lift=0.0, gamma=1.0, gain=1.0):
    x = np.arange(256) / 255.0
    y = np.clip((x * gain + lift), 0, 1) ** (1 / gamma)
    return np.clip(y * 255, 0, 255).astype(np.uint8)

def grade(img, sat=1.0, tint=(1, 1, 1), lift=0.0, gamma=1.0, gain=1.0):
    out = img
    if sat != 1.0:
        g = cv2.cvtColor(out, cv2.COLOR_BGR2GRAY)
        g3 = cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)
        out = cv2.addWeighted(out, sat, g3, 1 - sat, 0)
    if tint != (1, 1, 1):  # tint en RGB
        out = cv2.multiply(out, np.array([tint[2], tint[1], tint[0], 0.0]) , dtype=cv2.CV_8U) if False else \
              np.clip(out.astype(np.float32) * np.array([tint[2], tint[1], tint[0]], np.float32), 0, 255).astype(np.uint8)
    if lift or gamma != 1.0 or gain != 1.0:
        out = cv2.LUT(out, lut_curve(lift, gamma, gain))
    return out

_vig = None
def vignette(img, k=0.55):
    global _vig
    if _vig is None:
        y, x = np.ogrid[:H, :W]
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 * 0.8 + ((y - H / 2) / (H / 2)) ** 2)
        _vig = np.clip(1 - (np.clip(d - 0.55, 0, None) ** 1.6) * 1.0, 0, 1).astype(np.float32)
    v = 1 - k + k * _vig
    return (img.astype(np.float32) * v[..., None]).astype(np.uint8)

_grain = None
def grain(img, t, amt=7):
    global _grain
    if _grain is None:
        rng = np.random.default_rng(7)
        _grain = [rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32) for _ in range(6)]
    g = cv2.resize(_grain[int(t * FPS) % 6], (W, H), interpolation=cv2.INTER_LINEAR)
    return np.clip(img.astype(np.float32) + g[..., None] * amt, 0, 255).astype(np.uint8)

# ---------------------------------------------------------------- texto
FONTS = {'anton': WD + 'Anton-Regular.ttf', 'mono': WD + 'JetBrainsMono-Bold.ttf', 'inter': WD + 'Inter-SemiBold.ttf'}

@functools.lru_cache(maxsize=512)
def text_rgba(spec, size, font='anton', track=0, shadow=True):
    """spec: 'TEXTO|*CLAVE*|\\nOTRA LINEA'  — las palabras entre * van en lima. Devuelve RGBA numpy."""
    f = ImageFont.truetype(FONTS[font], size)
    lines = spec.split('\n')
    segs_l = []
    for ln in lines:
        parts = []; bold = False
        for p in ln.split('*'):
            if p: parts.append((p, LIMA if bold else BLANCO))
            bold = not bold
        segs_l.append(parts)
    lh = int(size * 1.08)
    widths = [sum(f.getlength(p) + track * max(0, len(p) - 1) for p, _ in parts) for parts in segs_l]
    tw = int(max(widths) + 80); th = int(lh * len(lines) + 80)
    img = Image.new('RGBA', (tw, th), (0, 0, 0, 0)); d = ImageDraw.Draw(img)
    for i, parts in enumerate(segs_l):
        x = (tw - widths[i]) / 2; y = 40 + i * lh
        for p, col in parts:
            if track:
                for ch in p:
                    d.text((x, y), ch, font=f, fill=col + (255,)); x += f.getlength(ch) + track
            else:
                d.text((x, y), p, font=f, fill=col + (255,)); x += f.getlength(p)
    if shadow:
        a = img.split()[3]
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0)); sh.putalpha(a.filter(ImageFilter.GaussianBlur(size * 0.12)).point(lambda v: int(v * 0.85)))
        base = Image.new('RGBA', img.size, (0, 0, 0, 0)); base.alpha_composite(sh, (0, int(size * 0.04))); base.alpha_composite(img)
        img = base
    return np.array(img)

def paste_rgba(frame, rgba, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.003: return
    h, w = rgba.shape[:2]
    if scale != 1.0 or rot:
        M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
        nw, nh = int(w * scale) + 4, int(h * scale) + 4
        M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
        rgba = cv2.warpAffine(rgba, M, (nw, nh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
        h, w = nh, nw
    x0 = int(round(cx - w / 2)); y0 = int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb: return
    sub = rgba[ya - y0:yb - y0, xa - x0:xb - x0].astype(np.float32)
    a = sub[..., 3:4] / 255.0 * alpha
    roi = frame[ya:yb, xa:xb].astype(np.float32)
    rgb = sub[..., 2::-1]  # RGBA -> BGR
    frame[ya:yb, xa:xb] = (roi * (1 - a) + rgb * a).astype(np.uint8)

# Textos: (entra, sale, spec, tamaño, y_centro, fuente, anim)
TXT = [
    (0.05, 1.35, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.40, 4.95, '¿Y SI EL SOL', 120, 600, 'anton', 'pop'),
    (2.30, 4.95, 'SE APAGARA', 150, 740, 'anton', 'pop'),
    (3.62, 4.95, '*DE GOLPE?*', 190, 910, 'anton', 'slam'),
    (5.10, 9.75, 'NO TE ENTERARÍAS', 92, 290, 'anton', 'pop'),
    (10.40, 12.55, 'LO QUE TARDA LA LUZ\nEN *LLEGAR*', 84, 1010, 'anton', 'pop'),
    (12.85, 19.70, 'LA *GRAVEDAD*\nVIAJA IGUAL DE RÁPIDO', 92, 330, 'anton', 'pop'),
    (16.40, 19.70, 'ALREDEDOR DE UN SOL\nQUE *YA NO EXISTE*', 84, 1130, 'anton', 'pop'),
    (21.70, 24.15, 'NOCHE.', 230, 1290, 'anton', 'slam'),
    (22.66, 24.15, 'EN *TODO* EL PLANETA', 88, 1475, 'anton', 'pop'),
    (24.35, 28.65, 'LA LUNA\nTAMBIÉN SE *APAGA*', 104, 330, 'anton', 'pop'),
    (26.70, 28.65, 'SOLO REFLEJA LA LUZ DEL SOL', 44, 1500, 'mono', 'fade'),
    (28.90, 33.55, 'SALE *DISPARADA*', 120, 330, 'anton', 'slam'),
    (30.40, 33.55, 'EN LÍNEA RECTA', 56, 470, 'mono', 'fade'),
    (33.80, 41.40, 'EL *FRÍO*', 150, 330, 'anton', 'slam'),
    (35.30, 38.95, '1 SEMANA', 52, 1665, 'mono', 'fade'),
    (39.30, 41.40, '1 AÑO', 52, 1665, 'mono', 'fade'),
    (41.65, 44.05, 'SIN *FOTOSÍNTESIS*', 108, 360, 'anton', 'pop'),
    (44.05, 46.30, 'LA MAYORÍA DE LAS PLANTAS\nMUERE EN *SEMANAS*', 86, 360, 'anton', 'pop'),
    (46.30, 48.50, 'LOS ÁRBOLES GRANDES:\n*DÉCADAS*', 104, 360, 'anton', 'pop'),
    (48.75, 52.25, 'LOS OCÉANOS SE CONGELAN\n*POR ARRIBA*', 88, 360, 'anton', 'pop'),
    (52.35, 56.40, 'EL HIELO HACE\nDE *MANTA*', 112, 360, 'anton', 'pop'),
    (54.40, 56.40, 'ABAJO: AGUA LÍQUIDA', 50, 1560, 'mono', 'fade'),
    (56.62, 58.10, '¿Y *NOSOTROS*?', 160, 820, 'anton', 'slam'),
    (58.10, 59.85, 'BAJO *TIERRA*', 140, 360, 'anton', 'pop'),
    (59.85, 61.05, 'ENERGÍA\n*GEOTÉRMICA*', 120, 360, 'anton', 'pop'),
    (61.05, 62.55, 'CULTIVOS CON\n*LUZ ARTIFICIAL*', 110, 360, 'anton', 'pop'),
    (62.55, 64.55, 'IGUAL SERÍA UNA\n*EXTINCIÓN MASIVA*', 104, 820, 'anton', 'slam'),
    (64.85, 67.55, '*TRANQUI:*', 170, 610, 'anton', 'slam'),
    (65.55, 67.55, 'EL SOL NO PUEDE\nAPAGARSE ASÍ', 92, 860, 'anton', 'pop'),
    (69.40, 70.70, 'DE COMBUSTIBLE', 56, 1170, 'mono', 'fade'),
]

def anim_params(kind, t, t0, t1):
    a_in = t - t0; a_out = t1 - t
    alpha = min(1.0, a_in / 0.10) * min(1.0, max(0.0, a_out / 0.18))
    if kind == 'slam':
        s = 1.0 + 0.6 * (1 - ease_out(a_in / 0.22)); alpha = min(1.0, a_in / 0.06) * min(1.0, max(0, a_out / 0.18))
    elif kind == 'pop':
        s = 0.82 + 0.18 * back_out(a_in / 0.30)
    else:
        s = 1.0
    s *= 1.0 + 0.025 * smooth((t - t0) / max(0.5, t1 - t0))   # deriva lenta (cámara viva)
    dy = -14 * smooth((t - t0) / max(0.5, t1 - t0))
    return s, alpha, dy

# ---------------------------------------------------------------- contadores
def fmt_mmss(sec):
    sec = max(0, sec); m = int(sec // 60); s = int(sec % 60); return f'{m}:{s:02d}'

def counters(fr, t):
    # 8:20 cuenta regresiva: 6.2 s -> 21.72 s (500 s de luz)
    T0, T1 = 6.2, 21.72
    if T0 - 0.2 <= t < 24.2:
        rem = 500 * (1 - min(1, max(0, (t - T0) / (T1 - T0))))
        txt = fmt_mmss(math.ceil(rem) if rem > 0 else 0)
        if t < 12.6:      # grande al medio (escena 2)
            size, cy, a = 300, 700, min(1, (t - (T0 - 0.2)) / 0.2)
            sc = 0.85 + 0.15 * back_out((t - T0 + 0.2) / 0.35)
        elif t < 19.75:   # chico arriba a la derecha (escena 3)
            size, cy, a, sc = 150, 0, 1.0, 1.0
        else:             # final del conteo (escena 4)
            size, cy, a = 260, 800, 1.0 if t < 21.72 else max(0, 1 - (t - 21.72) / 0.12)
            sc = 1.0 + (0.08 * (1 - ((t * 30) % 30) / 30) if t < 21.72 else 0)
        col_red = t >= 19.75 and t < 21.72
        rgba = text_rgba(('*' + txt + '*') if col_red else txt, size, 'anton')
        if t < 12.6 or t >= 19.75:
            paste_rgba(fr, rgba, W / 2, cy, sc, a)
            if t < 12.6:
                lab = text_rgba('MINUTOS · SEGUNDOS', 34, 'mono', 4)
                paste_rgba(fr, lab, W / 2, cy + 205, 1.0, a * 0.85)
        else:
            a3 = min(1, (t - 12.6) / 0.25) * (1 - smooth((t - 16.2) / 0.3))
            paste_rgba(fr, rgba, W / 2, 760, 1.0, a3)
            lab = text_rgba('LUZ EN CAMINO', 30, 'mono', 3); paste_rgba(fr, lab, W / 2, 880, 1.0, 0.85 * a3)
    # 30 km/s
    if 30.9 <= t < 33.55:
        v = 30 * ease_out((t - 30.9) / 1.0)
        rgba = text_rgba(f'*{v:.0f}* KM/S', 200, 'anton')
        paste_rgba(fr, rgba, W / 2, 1470, 0.9 + 0.1 * back_out((t - 30.9) / 0.3), min(1, (t - 30.9) / 0.1) * min(1, (33.55 - t) / 0.2))
    # temperatura
    if 34.4 <= t < 41.4:
        if t < 35.6: temp = 15 - 33 * ease_out((t - 34.4) / 1.2)
        elif t < 39.4: temp = -18
        else: temp = -18 - 55 * ease_out((t - 39.4) / 0.9)
        rgba = text_rgba(f'{round(temp):d} °C'.replace('-', '−'), 230, 'anton')
        a = min(1, (t - 34.4) / 0.15) * min(1, (41.4 - t) / 0.2)
        punch = 1.0 + 0.12 * (1 - ease_out((t - 35.6) / 0.3)) * (t >= 35.6) + 0.12 * (1 - ease_out((t - 39.4) / 0.3)) * (t >= 39.4)
        paste_rgba(fr, rgba, W / 2, 1480, punch, a)
    # 5.000 millones de años
    if 67.65 <= t < 70.7:
        v = 5000 * ease_out((t - 67.65) / 1.4)
        s = f'{int(v):,}'.replace(',', '.')
        rgba = text_rgba(f'*{s}*', 190, 'anton'); a = min(1, (t - 67.65) / 0.1) * min(1, (70.7 - t) / 0.2)
        paste_rgba(fr, rgba, W / 2, 880, 1.0, a)
        lab = text_rgba('MILLONES DE AÑOS', 96, 'anton'); paste_rgba(fr, lab, W / 2, 1040, 1.0, a)

# ---------------------------------------------------------------- escarcha (overlay del frío)
_frost = None
def frost(fr, amount):
    global _frost
    if amount <= 0.01: return fr
    if _frost is None:
        rng = np.random.default_rng(3)
        n = rng.random((H // 4, W // 4)).astype(np.float32)
        n = cv2.GaussianBlur(n, (0, 0), 1.6) * 0.9 + cv2.GaussianBlur(rng.random((H // 4, W // 4)).astype(np.float32), (0, 0), 5) * 1.0
        n = cv2.resize(n, (W, H)); n = (n - n.min()) / (n.max() - n.min())
        y, x = np.ogrid[:H, :W]
        d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.41
        _frost = (n * 0.35 + d * 1.0).astype(np.float32)
    thr = 1.12 - amount * 0.42
    m = np.clip((_frost - thr) * 4, 0, 1)[..., None] * 0.6
    ice = np.array([255, 238, 214], np.float32)  # BGR blanco azulado
    return (fr.astype(np.float32) * (1 - m) + ice * m).astype(np.uint8)

# ---------------------------------------------------------------- segmentos de imagen
# (inicio, fin, fuente, entrada_en_fuente, velocidad, opciones)
SEG = [
    (0.0, 5.0, ESC + 'esc01.mp4', 0.0, 1.0, {}),
    (5.0, 12.6, ESC + 'esc02.mp4', 0.0, 1.0, {}),
    (12.6, 19.75, ESC + 'esc03.mp4', 0.0, 1.0, {}),
    (19.75, 24.2, ESC + 'esc04.mp4', 0.0, 1.0, {}),
    (24.2, 28.7, ESC + 'esc05.mp4', 0.0, 1.0, {'fantasma': (26.25, 1.9)}),
    (28.7, 33.6, ESC + 'esc06.mp4', 0.0, 1.0, {}),
    (33.6, 41.45, ESC + 'esc07.mp4', 0.0, 1.0, {'frost': True}),
    (41.45, 44.05, CL + 'hoja-gotas-178484.mp4', 1.5, 1.0, {'g': 'hoja', 'z': (1.05, 1.18)}),
    (44.05, 46.3, CL + 'bosque-178720.mp4', 4.0, 1.0, {'g': 'bosque', 'z': (1.0, 1.10)}),
    (46.3, 48.55, CL + 'secuoya-171440.mp4', 3.0, 1.0, {'g': 'secuoya', 'z': (1.0, 1.08), 'cy': (0.55, 0.45)}),
    (48.55, 52.3, CL + 'lago-congelado-203510.mp4', 2.0, 1.0, {'g': 'hielo', 'z': (1.0, 1.10)}),
    (52.3, 56.45, CL + 'bajo-el-agua-63427.mp4', 4.0, 0.8, {'g': 'agua', 'z': (1.0, 1.06)}),
    (56.45, 58.1, ESC + 'esc07.mp4', 7.8, 0.0, {'frost': True, 'z': (1.0, 1.06), 'hold': True}),
    (58.1, 59.85, CL + 'cueva-64745.mp4', 6.0, 1.0, {'g': 'cueva', 'z': (1.0, 1.08)}),
    (59.85, 61.05, CL + 'aguas-termales-173258.mp4', 2.0, 1.0, {'g': 'termal', 'z': (1.0, 1.06)}),
    (61.05, 62.55, CL + 'hidroponia-175714.mp4', 6.0, 1.0, {'g': 'led', 'z': (1.0, 1.06)}),
    (62.55, 64.6, CL + 'bosque-nevado-190667.mp4', 0.5, 1.0, {'g': 'extincion', 'z': (1.0, 1.07)}),
    (64.6, 67.65, ESC + 'esc01.mp4', 4.97, -1.55, {'rev': True}),
    (67.65, 70.7, CL + 'cielo-amanecer-150399.mp4', 10.0, 1.0, {'g': 'amanecer', 'z': (1.0, 1.06)}),
    (70.7, 74.5, None, 0, 0, {'endcard': True}),
]

GR = {
    'hoja': None, 'bosque': dict(sat=0.35, tint=(0.95, 1.0, 1.05), lift=-0.02, gamma=0.9, gain=0.85),
    'secuoya': dict(sat=0.45, tint=(0.95, 1.0, 1.05), gamma=0.92, gain=0.9),
    'hielo': dict(sat=0.75, tint=(0.88, 0.97, 1.1), gamma=0.95, gain=0.9),
    'agua': dict(sat=0.8, tint=(0.75, 0.9, 1.0), gamma=0.85, gain=0.7),
    'cueva': dict(sat=0.6, tint=(1.05, 0.95, 0.85), gamma=0.85, gain=0.75),
    'termal': dict(sat=0.55, tint=(1.0, 0.98, 0.95), gamma=0.95, gain=0.85),
    'led': dict(sat=0.85, tint=(1.05, 0.55, 1.15), gamma=0.9, gain=0.85),
    'extincion': dict(sat=0.12, tint=(0.85, 0.92, 1.05), gamma=0.75, gain=0.55),
    'amanecer': dict(sat=1.1, tint=(1.05, 1.0, 0.95), gamma=1.0, gain=1.0),
}

_ghosts = {}
def _ghost(src, sec):
    if (src, sec) not in _ghosts:
        cap = cv2.VideoCapture(src); cap.set(cv2.CAP_PROP_POS_FRAMES, int(sec * 30)); ok, f = cap.read(); _ghosts[(src, sec)] = f
    return _ghosts[(src, sec)]

def seg_frame(t):
    for (a, b, src, sin, sp, o) in SEG:
        if a <= t < b: break
    u = (t - a) / (b - a)
    if o.get('endcard'): return endcard(t - a, b - a), o
    if o.get('hold'): st = sin
    elif o.get('rev'): st = sin + (t - a) * sp
    else: st = sin + (t - a) * sp
    img = reader(src, o.get('rev', False)).at(st)
    if img is None: img = np.zeros((H, W, 3), np.uint8)
    z0, z1 = o.get('z', (1.0, 1.0)); cy0, cy1 = o.get('cy', (0.5, 0.5)); cx0, cx1 = o.get('cx', (0.5, 0.5))
    z = z0 + (z1 - z0) * smooth(u)
    # punch de entrada en cada corte
    z *= 1.0 + 0.05 * (1 - ease_out((t - a) / 0.25))
    img = cover(img, z, cx0 + (cx1 - cx0) * smooth(u), cy0 + (cy1 - cy0) * u)
    if o.get('fantasma') and t > o['fantasma'][0]:
        ref = reader(src + '#ref').at(o['fantasma'][1]) if False else _ghost(src, o['fantasma'][1])
        k = 0.10 * smooth((t - o['fantasma'][0]) / 0.6)
        img = cv2.addWeighted(img, 1.0, cover(ref, z, 0.5, 0.5), k, 0)
    g = o.get('g')
    if g == 'hoja':   # la fotosíntesis se detiene: el verde se va apagando
        k = smooth((t - 42.2) / 1.6)
        img = grade(img, sat=1.0 - 0.85 * k, tint=(1.0 + 0.08 * k, 1.0 - 0.05 * k, 0.95 - 0.1 * k), gamma=1.0 - 0.15 * k, gain=0.95 - 0.2 * k)
    elif g:
        img = grade(img, **GR[g])
    if o.get('frost'):
        if t < 41.45: amt = smooth((t - 34.6) / 6.0) * 0.7
        else: amt = 0.7
        img = frost(img, amt)
    return img, o

_logo = None
def endcard(tl, dur):
    global _logo
    fr = np.zeros((H, W, 3), np.uint8); fr[:] = (61, 15, 10)  # azul noche BGR
    # puntos que derivan (fondo vivo)
    yy = (np.arange(0, H, 60) + tl * 20) % H
    for y in yy:
        for x in range(30, W, 60):
            cv2.circle(fr, (x, int(y)), 2, (120, 70, 40), -1, cv2.LINE_AA)
    if _logo is None:
        _logo = np.array(Image.open(WD + 'ttud-logo-principal-color-transparente.png').convert('RGBA'))
    s = 0.62 * (0.7 + 0.3 * back_out(tl / 0.45)); a = min(1, tl / 0.15)
    paste_rgba(fr, _logo, W / 2, 760, s, a)
    t2 = tl - 0.35
    if t2 > 0:
        r = text_rgba('AHORA TE TOCA A VOS', 92, 'anton'); paste_rgba(fr, r, W / 2, 1180, 0.85 + 0.15 * back_out(t2 / 0.3), min(1, t2 / 0.1))
    t3 = tl - 0.9
    if t3 > 0:
        r = text_rgba('*TIRAME UNA DUDA*\nEN LOS COMENTARIOS', 84, 'anton'); paste_rgba(fr, r, W / 2, 1370, 0.85 + 0.15 * back_out(t3 / 0.3), min(1, t3 / 0.1))
    return fr

FLASH = [(5.0, 0.18, 255), (21.72, 0.10, 255), (64.6, 0.25, 255)]

def render(n):
    t = n / FPS
    fr, o = seg_frame(t)
    fr = fr.copy()
    # destellos en golpes clave
    for tf, d, col in FLASH:
        if tf <= t < tf + d:
            k = 1 - (t - tf) / d; fr = cv2.addWeighted(fr, 1 - 0.8 * k, np.full_like(fr, col), 0.8 * k, 0)
    if not o.get('endcard'):
        fr = vignette(fr, 0.45)
    for (t0, t1, spec, size, cy, font, kind) in TXT:
        if t0 <= t < t1:
            s, a, dy = anim_params(kind, t, t0, t1)
            paste_rgba(fr, text_rgba(spec, size, font, 3 if font == 'mono' else 0), W / 2, cy + dy, s, a)
    counters(fr, t)
    fr = grain(fr, t, 5)
    # fundido final
    if t > DUR - 0.35: fr = (fr.astype(np.float32) * max(0, (DUR - t) / 0.35)).astype(np.uint8)
    return fr

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); n = int(round(t * FPS))
            cv2.imwrite(f'/tmp/ttd/st_{t:05.2f}.jpg', render(n), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n in range(N):
            p.stdin.write(render(n).tobytes())
            if n % 300 == 0: print('frame', n, flush=True)
        p.stdin.close(); p.wait(); print('done', p.returncode)
