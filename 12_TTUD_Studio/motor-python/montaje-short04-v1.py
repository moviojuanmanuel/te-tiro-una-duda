# TTUD · Short 04 «¿Y si cayera hoy un asteroide como el de los dinosaurios?» — montaje (sistema rápido)
# Reusa las escenas 3D del Short 02 + clips reales (Pixabay, sin IA) + motion graphics.
# Uso: python3 short04.py full OUT.mp4 | still t1 t2 ...
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short05 as P5   # formas (corazones/glow) reutilizables
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c04/'; E = '/tmp/ttd/esc/'
C2 = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/Videos/short02/'
M.DUR = 61.4
M.N = int(round(M.DUR * FPS))
NAR = (60, 150, 255)  # naranja BGR

M.GR.update({
    'espacio': dict(sat=0.9, tint=(0.95, 1.0, 1.08), gamma=0.95, gain=0.95),
    'mar':     dict(sat=0.6, tint=(0.85, 0.95, 1.1), gamma=0.8, gain=0.75),
    'tormenta': dict(sat=0.5, tint=(1.0, 0.95, 0.9), gamma=0.9, gain=0.95),
    'polvo':   dict(sat=0.25, tint=(1.05, 0.95, 0.85), gamma=0.75, gain=0.6),
    'extincion': dict(sat=0.12, tint=(0.95, 0.92, 0.88), gamma=0.75, gain=0.55),
    'hoy':     dict(sat=1.05, tint=(1.0, 1.0, 1.0), gamma=1.0, gain=1.0),
    'oscuro':  dict(sat=0.6, tint=(0.9, 0.95, 1.1), gamma=0.75, gain=0.45),
})

M.SEG = [
    (0.00, 5.75, C + 'h60700c.mp4', 0.0, 1.0, {'g': 'espacio', 'z': (1.0, 1.10), 'cx': (0.45, 0.50), 'crop': True}),
    (5.75, 9.50, C + 'h236105.mp4', 3.0, 1.0, {'g': 'espacio', 'z': (1.0, 1.08)}),
    (9.50, 16.25, E + 'esc04.mp4', 0.0, 0.25, {'z': (1.0, 1.12)}),
    (16.25, 19.10, C + 'h98724.mp4', 0.5, 1.0, {'g': 'mar', 'z': (1.0, 1.08)}),
    (19.10, 22.45, C + 'h283428.mp4', 33.0, 1.0, {'g': 'tormenta', 'z': (1.0, 1.06)}),
    (22.45, 27.70, C2 + 'bosque-178720.mp4', 4.0, 1.0, {'g': 'polvo', 'z': (1.0, 1.10)}),
    (27.70, 31.95, E + 'esc01.mp4', 0.5, 1.0, {'z': (1.0, 1.08)}),
    (31.95, 33.70, C + 'h26967.mp4', 4.0, 1.0, {'g': 'hoy', 'z': (1.0, 1.06), 'cx': (0.42, 0.42)}),
    (33.70, 38.70, C + 'h179780.mp4', 5.0, 1.0, {'g': 'hoy', 'z': (1.0, 1.08)}),
    (38.70, 43.95, None, 0, 0, {'diag': 'orbitas'}),
    (43.95, 53.30, None, 0, 0, {'diag': 'dart'}),
    (53.30, 57.40, None, 0, 0, {'diag': 'desvio'}),
    (57.40, 61.40, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.45, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.50, 5.70, '¿Y SI HOY CAYERA\nUN *ASTEROIDE*', 104, 330, 'anton', 'pop'),
    (3.95, 5.70, 'COMO EL DE LOS\n*DINOSAURIOS?*', 104, 1540, 'anton', 'slam'),
    (7.55, 9.45, '≈ EL TAMAÑO\nDE UNA *CIUDAD*', 92, 1520, 'anton', 'pop'),
    (10.35, 13.55, 'MILES DE MILLONES\nDE *BOMBAS ATÓMICAS*', 94, 330, 'anton', 'pop'),
    (13.60, 16.20, 'CRÁTER', 120, 300, 'anton', 'pop'),
    (16.30, 19.05, 'TERREMOTOS\nY *TSUNAMIS*', 120, 330, 'anton', 'pop'),
    (19.15, 22.40, 'POLVO Y HOLLÍN\nQUE *TAPAN EL SOL*', 100, 330, 'anton', 'pop'),
    (21.20, 22.40, 'DURANTE AÑOS', 56, 1600, 'mono', 'fade'),
    (22.50, 25.10, 'SIN LUZ, LAS PLANTAS\nDEJAN DE *CRECER*', 94, 330, 'anton', 'pop'),
    (25.15, 27.65, 'SE EXTINGUEN', 110, 300, 'anton', 'pop'),
    (27.75, 29.95, 'SI PASARA *HOY*…', 120, 330, 'anton', 'pop'),
    (29.95, 31.90, 'PERO HAY UNA\n*DIFERENCIA ENORME*', 100, 330, 'anton', 'pop'),
    (32.00, 33.65, 'AHORA *MIRAMOS*', 130, 330, 'anton', 'slam'),
    (33.75, 38.65, 'LA NASA YA ENCONTRÓ', 92, 330, 'anton', 'pop'),
    (36.80, 38.65, 'DE LOS ASTEROIDES\nDE *MÁS DE 1 KM*', 80, 1540, 'anton', 'pop'),
    (39.10, 43.90, 'NINGUNO CONOCIDO TIENE\nUNA CHANCE *SERIA*\nDE CHOCARNOS', 84, 330, 'anton', 'pop'),
    (42.30, 43.90, 'EN LOS PRÓXIMOS *100 AÑOS*', 72, 1640, 'anton', 'pop'),
    (44.00, 47.55, 'Y EN *2022*…', 150, 330, 'anton', 'slam'),
    (47.60, 51.55, 'CHOCAMOS UNA NAVE\nA *PROPÓSITO*', 100, 330, 'anton', 'pop'),
    (50.40, 51.55, 'MISIÓN DART · NASA', 44, 1700, 'mono', 'fade'),
    (51.60, 53.25, 'SU ÓRBITA', 100, 330, 'anton', 'pop'),
    (53.35, 57.35, 'CON *TIEMPO*,\nALCANZA', 120, 330, 'anton', 'pop'),
    (55.20, 57.35, 'PARA QUE *NO NOS PEGUE*', 80, 1560, 'anton', 'pop'),
]
M.FLASH = [(4.0, 0.12, 255), (10.0, 0.35, 255), (32.0, 0.10, 255), (44.0, 0.10, 255), (49.55, 0.18, 255)]

# ---------------------------------------------------------------- fondos dibujados
_stars = None
def starfield(t):
    global _stars
    if _stars is None:
        rng = np.random.default_rng(11); f = np.zeros((H, W, 3), np.uint8); f[:] = (18, 8, 5)
        for _ in range(900):
            x, y = int(rng.uniform(0, W)), int(rng.uniform(0, H)); b = int(rng.uniform(60, 230)); r = 1 if rng.random() < 0.85 else 2
            cv2.circle(f, (x, y), r, (b, b, b), -1, cv2.LINE_AA)
        _stars = f
    s = 1.0 + 0.02 * math.sin(t * 0.2)
    return M.cover(_stars, 1.04 + 0.03 * (t % 20) / 20)

def shaded_ball(fr, cx, cy, r, base=(150, 150, 160), light=(-0.6, -0.6)):
    """Esfera gris sombreada (asteroide simple)."""
    x0, y0, x1, y1 = int(cx - r - 2), int(cy - r - 2), int(cx + r + 3), int(cy + r + 3)
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
    if xa >= xb or ya >= yb: return
    yy, xx = np.mgrid[ya:yb, xa:xb].astype(np.float32)
    dx, dy = (xx - cx) / r, (yy - cy) / r; d2 = dx * dx + dy * dy
    m = np.clip((1 - d2) * r * 0.5, 0, 1)
    nz = np.sqrt(np.clip(1 - d2, 0, 1))
    lam = np.clip(-(dx * light[0] + dy * light[1]) * 0.7 + nz * 0.5, 0.05, 1.0)
    col = np.array(base, np.float32)[None, None, :] * lam[..., None]
    roi = fr[ya:yb, xa:xb].astype(np.float32)
    fr[ya:yb, xa:xb] = (roi * (1 - m[..., None]) + col * m[..., None]).astype(np.uint8)

def dashed(fr, pts, col, th=5, dash=26, gap=18):
    acc = 0; on = True
    for i in range(len(pts) - 1):
        p, q = np.array(pts[i], float), np.array(pts[i + 1], float)
        L = np.linalg.norm(q - p)
        if L == 0: continue
        s = 0
        while s < L:
            seg = min((dash if on else gap) - acc, L - s)
            a, b = p + (q - p) * s / L, p + (q - p) * (s + seg) / L
            if on: cv2.line(fr, tuple(a.astype(int)), tuple(b.astype(int)), col, th, cv2.LINE_AA)
            s += seg; acc += seg
            if acc >= (dash if on else gap): acc = 0; on = not on

def diag_orbitas(t, tl):
    fr = starfield(t).copy(); cx, cy = W / 2, 1160
    def sun(m, k):
        cv2.circle(m, (int(cx * k), int(cy * k)), int(46 * k), 255, -1, cv2.LINE_AA)
    glow_shape(fr, sun, (120, 230, 255), 1.0, 30)
    a_in = smooth(tl / 0.6)
    # órbita de la Tierra
    cv2.ellipse(fr, (int(cx), int(cy)), (330, 330), 0, 0, 360, (200, 160, 90), 2, cv2.LINE_AA)
    ang = t * 0.6; ex, ey = cx + 330 * math.cos(ang), cy + 330 * math.sin(ang)
    cv2.circle(fr, (int(ex), int(ey)), 16, (220, 150, 60), -1, cv2.LINE_AA)
    label(fr, 'TIERRA', ex, ey + 46, 38, 0.9)
    rng = np.random.default_rng(21); n = int(260 * a_in)
    for i in range(260):
        a = rng.uniform(230, 520); b = a * rng.uniform(0.75, 1.0); rot = rng.uniform(0, 6.28); ph = rng.uniform(0, 6.28); sp = 0.9 / (a / 300) ** 1.5
        if i >= n: continue
        th = ph + t * sp * 0.5
        x = cx + a * math.cos(th) * math.cos(rot) - b * math.sin(th) * math.sin(rot)
        y = cy + a * math.cos(th) * math.sin(rot) + b * math.sin(th) * math.cos(rot)
        cv2.circle(fr, (int(x), int(y)), 3, (170, 200, 210), -1, cv2.LINE_AA)
    return fr

# Didymos / Dimorphos
DC = (W / 2, 1120)
def dimo(t, after):
    # antes: órbita más grande y lenta; después del choque: un poco más chica y rápida
    if not after: rx, ry, w = 420, 150, 1.35
    else:
        k = smooth((t - 49.6) / 1.2); rx, ry, w = 420 - 42 * k, 150 - 15 * k, 1.35 + 0.08 * k
    th = t * w
    return DC[0] + rx * math.cos(th), DC[1] + ry * math.sin(th), rx, ry, math.sin(th)

T_IMP = 49.55
def diag_dart(t, tl):
    fr = starfield(t).copy()
    after = t >= T_IMP
    x, y, rx, ry, depth = dimo(t, after)
    # órbita (antes punteada gris, después lima)
    if after:
        k = smooth((t - 49.6) / 1.2)
        cv2.ellipse(fr, (int(DC[0]), int(DC[1])), (420, 150), 0, 0, 360, (90, 90, 90), 2, cv2.LINE_AA)
        cv2.ellipse(fr, (int(DC[0]), int(DC[1])), (int(rx), int(ry)), 0, 0, 360, LIMA_BGR, 3, cv2.LINE_AA)
    else:
        cv2.ellipse(fr, (int(DC[0]), int(DC[1])), (int(rx), int(ry)), 0, 0, 360, (150, 150, 150), 2, cv2.LINE_AA)
    def draw_dimo():
        shaded_ball(fr, x, y, 44, (140, 140, 150))
    if depth < 0: draw_dimo()
    shaded_ball(fr, DC[0], DC[1], 150, (150, 145, 140))
    if depth >= 0: draw_dimo()
    label(fr, 'DIDYMOS', DC[0], DC[1] + 215, 40, smooth(tl / 0.5))
    a_lab = smooth((t - 44.4) / 0.4)
    label(fr, 'DIMORPHOS', x, y - 78, 36, a_lab)
    # la nave
    if 47.7 <= t < T_IMP:
        xi, yi, _, _, _ = dimo(T_IMP, False)
        sx, sy = 60, 640
        u = smooth((t - 47.7) / (T_IMP - 47.7)) ** 1.6
        px, py = sx + (xi - sx) * u, sy + (yi - sy) * u
        cv2.line(fr, (int(sx + (xi - sx) * max(0, u - 0.25)), int(sy + (yi - sy) * max(0, u - 0.25))), (int(px), int(py)), (120, 200, 120), 3, cv2.LINE_AA)
        def d(m, k): cv2.circle(m, (int(px * k), int(py * k)), int(12 * k), 255, -1, cv2.LINE_AA)
        glow_shape(fr, d, LIMA_BGR, 1.0, 16)
        label(fr, 'DART', px, py - 46, 40, 1.0)
    if T_IMP <= t < T_IMP + 0.6:
        k = (t - T_IMP) / 0.6
        cv2.circle(fr, (int(x), int(y)), int(30 + 160 * ease_out(k)), (200, 240, 255), max(1, int(10 * (1 - k))), cv2.LINE_AA)
    # tiempos de órbita
    if t >= 50.7:
        a = smooth((t - 50.7) / 0.3)
        paste_rgba(fr, text_rgba('11 H 55 MIN', 70, 'anton'), W / 2, 1460, 1.0, a * (1 - 0.6 * smooth((t - 51.4) / 0.3)))
        if t >= 51.4:
            paste_rgba(fr, text_rgba('*11 H 23 MIN*', 70, 'anton'), W / 2, 1550, 1.0, smooth((t - 51.4) / 0.25))
        if t >= 51.65:
            paste_rgba(fr, text_rgba('*−32 MIN*', 200, 'anton'), W / 2, 1730, 0.85 + 0.15 * back_out((t - 51.65) / 0.3), smooth((t - 51.65) / 0.12))
    return fr

def diag_desvio(t, tl):
    fr = starfield(t).copy()
    ecx, ecy, er = W / 2 + 60, 1250, 150
    # la Tierra (esfera azul simple con borde de atmósfera)
    def atm(m, k): cv2.circle(m, (int(ecx * k), int(ecy * k)), int((er + 6) * k), 255, -1, cv2.LINE_AA)
    glow_shape(fr, atm, (255, 170, 90), 0.8, 26)
    shaded_ball(fr, ecx, ecy, er, (210, 140, 60), light=(0.5, -0.6))
    label(fr, 'TIERRA', ecx, ecy + er + 50, 40, 1.0)
    # trayectoria original (roja, punteada) y desviada (lima)
    S = np.array([120.0, 620.0]); Tgt = np.array([ecx, ecy])
    straight = [tuple(S + (Tgt - S) * u) for u in np.linspace(0, 1, 30)]
    dashed(fr, straight, ROJO_BGR, 4)
    k = smooth((tl - 0.5) / 1.6)
    bent = []
    for u in np.linspace(0, 1, 60):
        p = S + (Tgt - S) * u * 1.25
        off = np.array([1.0, -0.55]) * (u ** 2) * 520 * k
        bent.append(tuple(p + off))
    vis = int(len(bent) * min(1, tl / 2.2))
    if vis > 1: cv2.polylines(fr, [np.array(bent[:vis], np.int32)], False, LIMA_BGR, 6, cv2.LINE_AA)
    if vis > 1:
        hx, hy = bent[vis - 1]; shaded_ball(fr, hx, hy, 22, (140, 140, 150))
    return fr

_seg_frame_orig = M.seg_frame
def seg_frame4(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'orbitas': diag_orbitas, 'dart': diag_dart, 'desvio': diag_desvio}[d](t, tl)
        z = 1.0 + 0.05 * (1 - ease_out(tl / 0.25))
        if z > 1.001: f = M.cover(f, z)
        return f, o
    img, o = _seg_frame_orig(t)
    return img, o
M.seg_frame = seg_frame4

def overlays(fr, t):
    # 10 km
    if 6.3 <= t < 9.5:
        v = 10 * ease_out((t - 6.3) / 0.6); a = min(1, (t - 6.3) / 0.1) * min(1, (9.5 - t) / 0.15)
        paste_rgba(fr, text_rgba(f'*{v:.0f} KM*', 240, 'anton'), W / 2, 420, 0.9 + 0.1 * back_out((t - 6.3) / 0.3), a)
    # impacto: punto incandescente + onda expansiva sobre la Tierra
    if 9.95 <= t < 16.25:
        ix, iy = W / 2 - 120, 900
        k = (t - 9.95)
        glow = max(0.0, 1 - k / 6.0)
        def hot(m, kk): cv2.circle(m, (int(ix * kk), int(iy * kk)), int((26 + 14 * min(1, k)) * kk), 255, -1, cv2.LINE_AA)
        glow_shape(fr, hot, NAR, 0.95 * glow, 40)
        for j in range(3):
            kj = k - j * 0.35
            if 0 < kj < 2.2:
                r = int(40 + 330 * ease_out(kj / 2.2))
                cv2.circle(fr, (int(ix), int(iy)), r, (200, 235, 255), max(1, int(9 * (1 - kj / 2.2))), cv2.LINE_AA)
    # cráter ~200 km
    if 13.9 <= t < 16.25:
        v = 200 * ease_out((t - 13.9) / 0.9); a = min(1, (t - 13.9) / 0.1) * min(1, (16.25 - t) / 0.15)
        paste_rgba(fr, text_rgba(f'*~{v:.0f} KM*', 200, 'anton'), W / 2, 540, 1.0, a)
    # 3 de cada 4
    if 25.15 <= t < 27.7:
        a = min(1, (t - 25.15) / 0.15) * min(1, (27.7 - t) / 0.15)
        paste_rgba(fr, text_rgba('*3 DE CADA 4*\nESPECIES', 120, 'anton'), W / 2, 620, 0.9 + 0.1 * back_out((t - 25.15) / 0.3), a)
        for i in range(4):
            x = W / 2 + (i - 1.5) * 200; y = 1480
            dead = i < 3 and t > 25.9 + i * 0.25
            col = (90, 90, 90) if dead else LIMA_BGR
            cv2.circle(fr, (int(x), y), 62, col, -1, cv2.LINE_AA)
            if dead:
                cv2.line(fr, (int(x - 40), y - 40), (int(x + 40), y + 40), (30, 30, 30), 10, cv2.LINE_AA)
                cv2.line(fr, (int(x + 40), y - 40), (int(x - 40), y + 40), (30, 30, 30), 10, cv2.LINE_AA)
    # +95 %
    if 35.4 <= t < 38.7:
        v = 95 * ease_out((t - 35.4) / 0.9); a = min(1, (t - 35.4) / 0.1) * min(1, (38.7 - t) / 0.15)
        paste_rgba(fr, text_rgba(f'*+{v:.0f} %*', 260, 'anton'), W / 2, 560, 1.0, a)

M.counters = overlays

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); n = int(round(t * FPS))
            cv2.imwrite(f'/tmp/ttd/s4_{t:05.2f}.jpg', M.render(n), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n in range(M.N):
            p.stdin.write(M.render(n).tobytes())
            if n % 300 == 0: print('frame', n, flush=True)
        p.stdin.close(); p.wait(); print('done', p.returncode)
