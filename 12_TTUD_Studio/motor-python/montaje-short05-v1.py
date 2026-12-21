# TTUD · Short 05 «Los pulpos tienen tres corazones» — montaje (sistema rápido: clips reales + motion)
# Uso: python3 short05.py full OUT.mp4 | still t1 t2 ...
import sys, math, subprocess, functools
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba

C = '/tmp/ttd/c05/'
M.DUR = 46.6
M.N = int(round(M.DUR * FPS))

M.GR.update({
    'mar':    dict(sat=0.95, tint=(0.92, 1.0, 1.08), gamma=0.92, gain=0.92),
    'mar2':   dict(sat=0.85, tint=(0.88, 0.98, 1.12), gamma=0.88, gain=0.85),
    'frio':   dict(sat=0.7, tint=(0.8, 0.95, 1.15), gamma=0.85, gain=0.8),
    'azul':   dict(sat=0.9, tint=(0.85, 0.95, 1.1), gamma=0.8, gain=0.7),
})

# (inicio, fin, fuente, entrada, velocidad, opciones)
M.SEG = [
    (0.00, 4.35, C + 'h310715.mp4', 2.0, 1.0, {'g': 'mar', 'z': (1.0, 1.12), 'cx': (0.38, 0.40)}),
    (4.35, 9.45, C + 'h345470.mp4', 0.0, 1.0, {'g': 'mar', 'z': (1.05, 1.18), 'cx': (0.30, 0.34)}),
    (9.45, 13.25, C + 'h311062.mp4', 3.0, 1.0, {'g': 'mar2', 'z': (1.0, 1.10), 'cx': (0.52, 0.55)}),
    (13.25, 18.35, C + 'h216284.mp4', 1.0, 1.0, {'g': 'mar2', 'z': (1.0, 1.08), 'cx': (0.58, 0.55)}),
    (18.35, 22.25, C + 'p1198.mp4', 30.0, 1.0, {'g': 'mar', 'z': (1.0, 1.08), 'cx': (0.45, 0.50)}),
    (22.25, 29.95, C + 'h37712.mp4', 2.0, 1.0, {'g': 'azul', 'z': (1.0, 1.08)}),
    (29.95, 36.70, C + 'h54820.mp4', 1.0, 1.0, {'g': 'frio', 'z': (1.0, 1.10)}),
    (36.70, 39.60, C + 'h253705.mp4', 1.0, 1.0, {'g': 'mar', 'z': (1.0, 1.08), 'cx': (0.55, 0.52)}),
    (39.60, 42.60, C + 'h345469.mp4', 0.5, 1.0, {'g': 'mar', 'z': (1.0, 1.10), 'cx': (0.40, 0.42)}),
    (42.60, 46.60, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.30, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.35, 4.30, '¿SABÍAS QUE LOS PULPOS', 92, 330, 'anton', 'pop'),
    (2.95, 4.30, 'TIENEN *3 CORAZONES?*', 120, 470, 'anton', 'slam'),
    (4.40, 9.40, '*2* TRABAJAN SOLO\nPARA LAS BRANQUIAS', 92, 330, 'anton', 'pop'),
    (9.50, 13.20, 'EL *3.º*, EL MÁS GRANDE', 96, 330, 'anton', 'pop'),
    (11.40, 13.20, 'MANDA LA SANGRE\nA TODO EL CUERPO', 64, 1560, 'anton', 'pop'),
    (13.30, 14.70, 'LO *RARO*:', 170, 330, 'anton', 'slam'),
    (14.70, 18.30, 'CUANDO NADA…', 110, 330, 'anton', 'pop'),
    (17.30, 18.30, 'SE *DETIENE*', 140, 480, 'anton', 'slam'),
    (18.40, 22.20, 'NADAR LO *AGOTA*', 120, 330, 'anton', 'slam'),
    (20.30, 22.20, 'PREFIERE ARRASTRARSE\nPOR EL FONDO', 70, 1560, 'anton', 'pop'),
    (22.30, 24.95, 'SU SANGRE NO ES ROJA', 92, 330, 'anton', 'pop'),
    (23.85, 24.95, 'ES *AZUL*', 150, 470, 'anton', 'slam'),
    (25.05, 29.90, 'EN VEZ DE *HIERRO*\nUSA *COBRE*', 104, 330, 'anton', 'pop'),
    (29.40, 29.90, 'HEMOCIANINA', 44, 1640, 'mono', 'fade'),
    (30.00, 32.95, 'AGUAS *FRÍAS*\nY CON POCO *OXÍGENO*', 96, 330, 'anton', 'pop'),
    (32.95, 36.65, 'NECESITA MÁS *EMPUJE*', 100, 330, 'anton', 'pop'),
    (34.70, 36.65, '3 CORAZONES', 80, 1560, 'anton', 'pop'),
    (37.20, 39.55, '*3* CORAZONES', 130, 330, 'anton', 'slam'),
    (38.60, 39.55, 'SANGRE *AZUL*', 110, 480, 'anton', 'slam'),
    (39.70, 42.55, 'Y CAMBIA DE *COLOR*\nEN UN INSTANTE', 98, 330, 'anton', 'pop'),
]
M.FLASH = [(2.95, 0.12, 255), (17.38, 0.10, 255), (23.90, 0.12, 255), (37.26, 0.10, 255)]

LIMA_BGR = (50, 244, 198); ROJO_BGR = (72, 92, 255); AZUL_BGR = (255, 140, 40)

# ---------------------------------------------------------------- formas
def heart_poly(cx, cy, s, n=80):
    t = np.linspace(0, 2 * np.pi, n)
    x = 16 * np.sin(t) ** 3
    y = -(13 * np.cos(t) - 5 * np.cos(2 * t) - 2 * np.cos(3 * t) - np.cos(4 * t))
    return np.stack([cx + x * s / 17, cy + y * s / 17], 1).astype(np.int32)

def glow_shape(fr, draw, color, alpha=1.0, glow=18):
    """draw(layer) dibuja en blanco; se colorea, se le agrega brillo y se compone."""
    if alpha <= 0.01: return
    m = np.zeros((H // 2, W // 2), np.uint8); draw(m, 0.5)
    g = cv2.GaussianBlur(m, (0, 0), glow / 2)
    m = cv2.resize(m, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
    g = cv2.resize(g, (W, H), interpolation=cv2.INTER_LINEAR).astype(np.float32) / 255
    a = np.clip(m + g * 0.6, 0, 1)[..., None] * alpha
    col = np.array(color, np.float32)
    fr[:] = (fr.astype(np.float32) * (1 - a) + col * a).astype(np.uint8)

def beat(t, bpm=72, phase=0.0):
    p = ((t * bpm / 60) + phase) % 1.0
    return math.exp(-((p - 0.0) / 0.08) ** 2) + 0.55 * math.exp(-((p - 0.22) / 0.07) ** 2) + math.exp(-((p - 1.0) / 0.08) ** 2)

def hearts(fr, t, specs):
    # specs: [(cx, cy, size, color, phase, alpha)]
    def d(m, k):
        for cx, cy, s, col, ph, al in specs:
            ss = s * (1 + 0.14 * beat(t, 72, ph))
            cv2.fillPoly(m, [heart_poly(cx * k, cy * k, ss * k)], 255, cv2.LINE_AA)
    # un solo color por llamada
    glow_shape(fr, d, specs[0][3], specs[0][5])

def label(fr, s, x, y, size=40, a=1.0):
    paste_rgba(fr, text_rgba(s, size, 'mono', 3), x, y, 1.0, a)

def ecg(fr, t, t0, tflat, x0=90, x1=990, y=1480, a=1.0):
    """Línea de pulso que se dibuja; a partir de tflat queda plana y roja."""
    if a <= 0.01: return
    span = x1 - x0; speed = 420.0
    head = (t - t0) * speed
    pts_ok, pts_flat = [], []
    for i in range(0, 1400, 4):
        xs = i
        if xs > head: break
        tt = t0 + xs / speed
        p = (xs / 220.0) % 1.0
        amp = 0 if tt > tflat else (-160 * math.exp(-((p - 0.5) / 0.03) ** 2) + 50 * math.exp(-((p - 0.56) / 0.03) ** 2) - 25 * math.exp(-((p - 0.75) / 0.06) ** 2))
        X = x0 + (xs % span)
        (pts_flat if tt > tflat else pts_ok).append((X, y + amp, xs))
    lay = fr.copy()
    def poly(pts, col):
        seg = []
        last = None
        for X, Y, xs in pts:
            if last is not None and X < last:
                if len(seg) > 1: cv2.polylines(lay, [np.array(seg, np.int32)], False, col, 7, cv2.LINE_AA)
                seg = []
            seg.append((X, Y)); last = X
        if len(seg) > 1: cv2.polylines(lay, [np.array(seg, np.int32)], False, col, 7, cv2.LINE_AA)
    kf = smooth((t - tflat) / 0.35)
    poly(pts_ok[-int(span / 4):], tuple(int(c * (1 - 0.8 * kf)) for c in LIMA_BGR)); poly(pts_flat[-int(span / 4):], ROJO_BGR)
    if kf > 0:
        flat = lay.copy(); cv2.line(flat, (x0, int(y)), (x1, int(y)), ROJO_BGR, 8, cv2.LINE_AA)
        lay = cv2.addWeighted(lay, 1 - kf, flat, kf, 0)
    fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)

def drop(fr, t, cx, cy, s, col, a):
    def d(m, k):
        c = (int(cx * k), int(cy * k + s * k * 0.35)); r = int(s * k * 0.55)
        cv2.circle(m, c, r, 255, -1, cv2.LINE_AA)
        tri = np.array([[cx * k, cy * k - s * k * 0.85], [cx * k - r * 0.92, cy * k + s * k * 0.22], [cx * k + r * 0.92, cy * k + s * k * 0.22]], np.int32)
        cv2.fillPoly(m, [tri], 255, cv2.LINE_AA)
    glow_shape(fr, d, col, a, 24)

def lerp_col(a, b, k): return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))

def thermo(fr, t, t0, t1, x=W / 2, y=1500):
    a = min(1, (t - t0) / 0.2) * min(1, (t1 - t) / 0.2)
    if a <= 0: return
    v = 15 - 13 * ease_out((t - t0 - 0.3) / 1.2)
    paste_rgba(fr, text_rgba(f'*{round(v)} °C*', 200, 'anton'), x, y, 1.0, a)

def overlays(fr, t):
    # 1) tres corazones aparecen sobre el pulpo
    if 2.95 <= t < 4.35:
        k = back_out((t - 2.95) / 0.35); a = min(1, (t - 2.95) / 0.1) * min(1, (4.35 - t) / 0.15)
        hearts(fr, t, [(300, 1250, 70 * k, LIMA_BGR, 0.0, a), (W - 300, 1250, 70 * k, LIMA_BGR, 0.0, a), (W / 2, 1180, 110 * k, LIMA_BGR, 0.3, a)])
    # 2) dos corazones branquiales
    if 4.6 <= t < 9.45:
        a = min(1, (t - 4.6) / 0.2) * min(1, (9.45 - t) / 0.15)
        k1 = back_out((t - 4.6) / 0.35); k2 = back_out((t - 5.0) / 0.35)
        hearts(fr, t, [(330, 1300, 85 * k1, LIMA_BGR, 0.0, a), (W - 330, 1300, 85 * k2, LIMA_BGR, 0.0, a)])
        label(fr, 'BRANQUIA', 330, 1470, 40, a); label(fr, 'BRANQUIA', W - 330, 1470, 40, a)
        # partículas de oxígeno que suben (aparecen con "oxígeno")
        if t > 8.0:
            ao = min(1, (t - 8.0) / 0.3) * a
            rng = np.random.default_rng(5)
            for i in range(26):
                px = rng.uniform(150, W - 150); ph = rng.uniform(0, 1)
                py = 1450 - ((t * 160 + ph * 700) % 700)
                cv2.circle(fr, (int(px), int(py)), int(rng.uniform(5, 11)), (255, 240, 200), -1, cv2.LINE_AA)
    # 3) corazón principal
    if 9.9 <= t < 13.25:
        a = min(1, (t - 9.9) / 0.2) * min(1, (13.25 - t) / 0.15)
        hearts(fr, t, [(W / 2, 1160, 150 * back_out((t - 9.9) / 0.4), ROJO_BGR, 0.0, a)])
    # 4) pulso que se aplana
    if 14.7 <= t < 18.35:
        a = min(1, (t - 14.7) / 0.2) * min(1, (18.35 - t) / 0.15)
        ecg(fr, t, 14.7, 17.38, a=a, y=1500)
    # 6) gota de sangre roja → azul
    if 22.4 <= t < 25.0:
        a = min(1, (t - 22.4) / 0.2) * min(1, (25.0 - t) / 0.15)
        k = smooth((t - 23.6) / 0.45)
        drop(fr, t, W / 2, 1150 + 10 * math.sin(t * 3), 210 * back_out((t - 22.4) / 0.4), lerp_col(ROJO_BGR, AZUL_BGR, k), a)
    # Fe → Cu
    if 25.6 <= t < 29.95:
        a = min(1, (t - 25.6) / 0.2) * min(1, (29.95 - t) / 0.15)
        paste_rgba(fr, text_rgba('Fe', 230, 'anton'), 320, 1150, 0.9 + 0.1 * back_out((t - 25.6) / 0.3), a * (1 - 0.55 * smooth((t - 26.3) / 0.4)))
        if t > 26.25:
            paste_rgba(fr, text_rgba('→', 150, 'anton'), W / 2, 1150, 1.0, a * min(1, (t - 26.25) / 0.15))
            paste_rgba(fr, text_rgba('*Cu*', 230, 'anton'), W - 320, 1150, 0.85 + 0.15 * back_out((t - 26.3) / 0.3), a * min(1, (t - 26.3) / 0.1))
        label(fr, 'HIERRO', 320, 1330, 40, a * 0.9)
        if t > 26.3: label(fr, 'COBRE', W - 320, 1330, 40, a * 0.9)
    # 7) frío
    thermo(fr, t, 30.4, 32.95)
    if 33.4 <= t < 36.7:
        a = min(1, (t - 33.4) / 0.2) * min(1, (36.7 - t) / 0.15)
        hearts(fr, t, [(W / 2 - 220, 1240, 80, LIMA_BGR, 0.0, a), (W / 2 + 220, 1240, 80, LIMA_BGR, 0.0, a), (W / 2, 1180, 115, LIMA_BGR, 0.3, a)])
    # 8) resumen
    if 37.26 <= t < 39.6:
        a = min(1, (t - 37.26) / 0.1) * min(1, (39.6 - t) / 0.15)
        hearts(fr, t, [(W / 2 - 170, 1500, 55, LIMA_BGR, 0.0, a), (W / 2 + 170, 1500, 55, LIMA_BGR, 0.0, a), (W / 2, 1450, 80, LIMA_BGR, 0.3, a)])

M.counters = overlays

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); n = int(round(t * FPS))
            cv2.imwrite(f'/tmp/ttd/s5_{t:05.2f}.jpg', M.render(n), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n in range(M.N):
            p.stdin.write(M.render(n).tobytes())
            if n % 300 == 0: print('frame', n, flush=True)
        p.stdin.close(); p.wait(); print('done', p.returncode)
