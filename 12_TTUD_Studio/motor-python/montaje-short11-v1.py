# TTUD · Short 11 «La computadora de hace 2.000 años» (mecanismo de Anticitera) — montaje (sistema rápido)
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c11/'; E = '/tmp/ttd/esc/'
M.DUR = 51.7
M.N = int(round(M.DUR * FPS))
BRONCE = (60, 130, 190)

M.GR.update({
    'agua':   dict(sat=0.85, tint=(0.9, 1.0, 1.05), gamma=0.92, gain=0.9),
    'bronce': dict(sat=0.9, tint=(1.08, 1.0, 0.88), gamma=0.95, gain=0.95),
    'piedra2': dict(sat=0.7, tint=(1.04, 1.0, 0.92), gamma=0.9, gain=0.85),
})

M.SEG = [
    (0.00, 4.60, C + 'h9846.mp4', 1.0, 1.0, {'g': 'bronce', 'z': (1.1, 1.25)}),
    (4.60, 13.80, C + 'h751c.mp4', 0.5, 1.0, {'g': 'agua', 'z': (1.0, 1.12), 'cx': (0.45, 0.55)}),
    (13.80, 18.80, C + 'h750c.mp4', 0.2, 0.75, {'g': 'agua', 'z': (1.0, 1.10)}),
    (18.80, 23.60, None, 0, 0, {'diag': 'rayosx'}),
    (23.60, 28.20, None, 0, 0, {'diag': 'engranajes'}),
    (28.20, 30.50, C + 'h34855.mp4', 1.0, 1.0, {'g': 'bronce', 'z': (1.0, 1.10)}),
    (30.50, 35.50, E + 'esc03.mp4', 1.0, 1.0, {'z': (1.0, 1.08)}),
    (35.50, 39.30, C + 'h235988.mp4', 2.0, 1.0, {'z': (1.0, 1.10), 'cx': (0.55, 0.55)}),
    (39.30, 44.80, C + 'h9846.mp4', 6.0, 1.0, {'g': 'bronce', 'z': (1.3, 1.5)}),
    (44.80, 47.70, C + 'h51132.mp4', 8.0, 1.0, {'g': 'piedra2', 'z': (1.0, 1.08), 'cx': (0.50, 0.50)}),
    (47.70, 51.70, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.40, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.42, 4.55, '¿EXISTIÓ UNA *COMPUTADORA*\nHACE MÁS DE 2.000 AÑOS?', 88, 330, 'anton', 'pop'),
    (6.50, 9.30, 'BUZOS QUE BUSCABAN\n*ESPONJAS*', 100, 300, 'anton', 'pop'),
    (9.36, 13.75, 'ISLA DE *ANTICITERA*', 100, 300, 'anton', 'pop'),
    (10.40, 13.75, 'GRECIA', 44, 420, 'mono', 'fade'),
    (11.04, 13.75, 'UN BARCO HUNDIDO\nHACE ~2.000 AÑOS', 88, 1540, 'anton', 'pop'),
    (13.85, 15.55, 'ENTRE ESTATUAS Y ÁNFORAS…', 84, 300, 'anton', 'pop'),
    (15.60, 18.75, 'UN BLOQUE DE\n*BRONCE CORROÍDO*', 104, 300, 'anton', 'pop'),
    (17.30, 18.75, 'QUE NADIE *ENTENDIÓ*', 90, 1560, 'anton', 'slam'),
    (18.85, 23.55, 'DÉCADAS DESPUÉS:\n*RAYOS X* Y TOMOGRAFÍAS', 92, 300, 'anton', 'pop'),
    (28.25, 30.45, 'UNA *CALCULADORA*\n*ASTRONÓMICA*', 110, 330, 'anton', 'slam'),
    (30.55, 35.45, 'GIRABAS UNA *MANIVELA*…', 96, 300, 'anton', 'pop'),
    (35.55, 39.25, 'PREDECÍA *ECLIPSES*', 110, 300, 'anton', 'pop'),
    (36.90, 39.25, 'Y LAS FECHAS DE LOS\n*JUEGOS OLÍMPICOS*', 90, 1540, 'anton', 'pop'),
    (39.35, 44.75, 'EUROPA NO HIZO ALGO ASÍ\nHASTA LOS *RELOJES MEDIEVALES*', 80, 300, 'anton', 'pop'),
    (43.00, 44.75, '+1.000 AÑOS DESPUÉS', 100, 1560, 'anton', 'slam'),
    (44.85, 47.65, '¿Y QUIÉN LO *CONSTRUYÓ*?', 104, 300, 'anton', 'pop'),
    (45.80, 47.65, 'TODAVÍA NO LO SABEMOS', 70, 1600, 'anton', 'pop'),
]
M.FLASH = [(5.00, 0.10, 255), (17.30, 0.08, 255), (28.25, 0.10, 255), (43.00, 0.08, 255)]

def gear_poly(cx, cy, r, teeth, ang, depth=None):
    depth = depth or max(6, r * 0.12)
    pts = []
    n = teeth * 4
    for i in range(n):
        th = ang + 2 * math.pi * i / n
        rr = r + (depth if (i % 4) in (1, 2) else 0)
        pts.append((cx + rr * math.cos(th), cy + rr * math.sin(th)))
    return np.array(pts, np.int32)

def draw_gear(fr, cx, cy, r, teeth, ang, col, fill=True, th=3):
    poly = gear_poly(cx, cy, r, teeth, ang)
    if fill:
        cv2.fillPoly(fr, [poly], col, cv2.LINE_AA)
        dk = tuple(int(c * 0.55) for c in col)
        cv2.circle(fr, (int(cx), int(cy)), int(r * 0.72), dk, max(2, int(r * 0.08)), cv2.LINE_AA)
        for k in range(4):
            a = ang + k * math.pi / 2
            cv2.line(fr, (int(cx), int(cy)), (int(cx + r * 0.7 * math.cos(a)), int(cy + r * 0.7 * math.sin(a))), dk, max(2, int(r * 0.07)), cv2.LINE_AA)
        cv2.circle(fr, (int(cx), int(cy)), int(r * 0.14), dk, -1, cv2.LINE_AA)
    else:
        cv2.polylines(fr, [poly], True, col, th, cv2.LINE_AA)
        cv2.circle(fr, (int(cx), int(cy)), int(r * 0.14), col, th, cv2.LINE_AA)

# tren de engranajes (radio ∝ dientes, giro inverso)
GEARS = [(400, 1000, 190, 48, 1), (400 + 190 + 120 + 12, 1000, 120, 30, -1), (722, 1000 - 120 - 70 - 12, 70, 18, 1),
         (300, 1000 + 190 + 90 + 12, 90, 22, -1), (822, 1000 + 120 + 150 + 12, 150, 38, 1)]
def gears(fr, t, fill=True, col=BRONCE, th=3, a=1.0):
    lay = fr.copy()
    for (x, y, r, n, d) in GEARS:
        ang = d * t * 0.9 * (48 / n)
        draw_gear(lay, x, y, r, n, ang, col, fill, th)
    fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)

def diag_rayosx(t, tl):
    fr = np.zeros((H, W, 3), np.uint8); fr[:] = (25, 18, 14)
    # bloque corroído
    rng = np.random.default_rng(5)
    blob = np.array([[180, 620], [880, 560], [960, 1300], [820, 1520], [240, 1480], [140, 1100]], np.int32)
    cv2.fillPoly(fr, [blob], (55, 85, 75), cv2.LINE_AA)
    for i in range(400):
        x, y = rng.uniform(160, 940), rng.uniform(580, 1500)
        if cv2.pointPolygonTest(blob, (float(x), float(y)), False) > 0:
            cv2.circle(fr, (int(x), int(y)), int(rng.uniform(4, 16)), (40 + int(rng.uniform(0, 40)), 70 + int(rng.uniform(0, 40)), 60), -1, cv2.LINE_AA)
    # barrido de rayos X: lo que queda arriba del escáner se ve por dentro
    sy = int(560 + (1520 - 560) * smooth((tl - 0.6) / 3.2))
    xr = fr.copy(); xr[:] = (60, 40, 25)
    gears(xr, t * 0.15, fill=False, col=(255, 240, 210), th=4)
    xr = cv2.GaussianBlur(xr, (0, 0), 1.0)
    fr[560:sy] = xr[560:sy]
    cv2.line(fr, (100, sy), (W - 100, sy), (255, 255, 200), 4, cv2.LINE_AA)
    def gl(m, k): cv2.line(m, (int(100 * k), int(sy * k)), (int((W - 100) * k), int(sy * k)), 255, max(1, int(6 * k)), cv2.LINE_AA)
    glow_shape(fr, gl, (255, 255, 200), 0.8, 20)
    return fr

def diag_engranajes(t, tl):
    fr = np.zeros((H, W, 3), np.uint8)
    y = np.linspace(0, 1, H)[:, None]
    fr[:] = (np.array([30, 25, 20], np.float32) * (1 - y) + np.array([12, 10, 8], np.float32) * y)[:, None, :].astype(np.uint8)
    gears(fr, t, fill=True, a=smooth(tl / 0.4))
    v = 30 * ease_out((tl - 0.2) / 1.0)
    paste_rgba(fr, text_rgba(f'*+{int(v)}* ENGRANAJES', 130, 'anton'), W / 2, 360, 1.0, smooth(tl / 0.15))
    if tl > 2.2:
        a = smooth((tl - 2.2) / 0.2)
        paste_rgba(fr, text_rgba('DIENTES DE *~1 MM*', 96, 'anton'), W / 2, 1640, 0.9 + 0.1 * back_out((tl - 2.2) / 0.3), a)
    return fr

_orig = P4._seg_frame_orig
def seg_frame11(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'rayosx': diag_rayosx, 'engranajes': diag_engranajes}[d](t, tl)
        z = 1.0 + 0.04 * smooth(tl / max(1.0, b - a)) + 0.05 * (1 - ease_out(tl / 0.25))
        return M.cover(f, z), o
    return _orig(t)
M.seg_frame = seg_frame11

def overlays(fr, t):
    if 5.0 <= t < 6.5:
        a = min(1, (t - 5.0) / 0.1) * min(1, (6.5 - t) / 0.15)
        paste_rgba(fr, text_rgba('*1901*', 260, 'anton'), W / 2, 900, 0.9 + 0.1 * back_out((t - 5.0) / 0.3), a)
    if 33.0 <= t < 35.5:
        a = min(1, (t - 33.0) / 0.15) * min(1, (35.5 - t) / 0.15)
        for i, s in enumerate(['SOL', 'LUNA', 'PLANETAS']):
            if t < 33.0 + i * 0.45: continue
            ai = a * smooth((t - 33.0 - i * 0.45) / 0.2)
            x = W / 2 + (i - 1) * 300; y = 1600
            cv2.rectangle(fr, (int(x - 130), y - 50), (int(x + 130), y + 50), (20, 20, 20), -1)
            cv2.rectangle(fr, (int(x - 130), y - 50), (int(x + 130), y + 50), LIMA_BGR, 3, cv2.LINE_AA)
            paste_rgba(fr, text_rgba(s, 64, 'anton'), x, y, 1.0, ai)

M.counters = overlays

if __name__ == '__main__':
    tag = 's11'
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); cv2.imwrite(f'/tmp/ttd/{tag}_{t:05.2f}.jpg', M.render(int(round(t * FPS))), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n in range(M.N):
            p.stdin.write(M.render(n).tobytes())
            if n % 300 == 0: print('frame', n, flush=True)
        p.stdin.close(); p.wait(); print('done', p.returncode)
