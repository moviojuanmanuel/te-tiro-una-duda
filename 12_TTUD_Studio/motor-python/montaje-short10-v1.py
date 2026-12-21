# TTUD · Short 10 «El Bloop» — montaje (sistema rápido)
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c10/'; C5 = '/tmp/ttd/c05/'
M.DUR = 53.6
M.N = int(round(M.DUR * FPS))
CIAN = (255, 220, 120)

M.GR.update({
    'abismo': dict(sat=0.8, tint=(0.85, 0.95, 1.1), gamma=0.85, gain=0.8),
    'azul2':  dict(sat=0.9, tint=(0.9, 0.97, 1.08), gamma=0.95, gain=0.95),
    'hielo2': dict(sat=0.8, tint=(0.92, 0.98, 1.08), gamma=0.95, gain=0.92),
    'monstruo': dict(sat=0.6, tint=(1.15, 0.8, 0.8), gamma=0.8, gain=0.75),
})

M.SEG = [
    (0.00, 4.40, C + 'h229623.mp4', 1.0, 1.0, {'g': 'abismo', 'z': (1.0, 1.12), 'cx': (0.40, 0.42)}),
    (4.40, 10.20, C5 + 'h37712.mp4', 1.0, 1.0, {'g': 'abismo', 'z': (1.0, 1.08)}),
    (10.20, 14.80, None, 0, 0, {'diag': 'hidro'}),
    (14.80, 19.10, None, 0, 0, {'diag': 'espectro'}),
    (19.10, 23.50, None, 0, 0, {'diag': 'distancia'}),
    (23.50, 29.10, None, 0, 0, {'diag': 'blup'}),
    (29.10, 33.90, C + 'h244188.mp4', 0.5, 1.0, {'g': 'azul2', 'z': (1.0, 1.10), 'ilus': True}),
    (33.90, 37.40, C + 'h229623.mp4', 7.0, 1.0, {'g': 'monstruo', 'z': (1.15, 1.35), 'cx': (0.40, 0.42)}),
    (37.40, 41.00, C + 'h207981.mp4', 3.0, 1.0, {'g': 'hielo2', 'z': (1.0, 1.08), 'cx': (0.60, 0.60)}),
    (41.00, 47.40, C + 'h53906.mp4', 2.0, 1.0, {'g': 'hielo2', 'z': (1.0, 1.10), 'cx': (0.68, 0.66)}),
    (47.40, 49.60, C + 'h47615.mp4', 2.0, 1.0, {'g': 'hielo2', 'z': (1.0, 1.06), 'cx': (0.42, 0.42)}),
    (49.60, 53.60, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.30, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.34, 4.35, '¿QUÉ HAY EN LO\nMÁS *PROFUNDO* DEL OCÉANO?', 96, 330, 'anton', 'pop'),
    (6.34, 10.15, 'CIENTÍFICOS DE LA *NOAA*', 92, 330, 'anton', 'pop'),
    (7.86, 10.15, 'LA AGENCIA DEL OCÉANO DE EE. UU.', 42, 450, 'mono', 'fade'),
    (10.25, 14.75, 'BUSCABAN\n*VOLCANES SUBMARINOS*', 100, 300, 'anton', 'pop'),
    (14.85, 19.05, 'UN SONIDO *RARÍSIMO*', 100, 300, 'anton', 'pop'),
    (17.10, 19.05, 'GRAVE Y *FORTÍSIMO*', 100, 1600, 'anton', 'slam'),
    (19.15, 23.45, 'LO CAPTARON MICRÓFONOS\nA MÁS DE', 84, 300, 'anton', 'pop'),
    (23.55, 27.85, 'ACELERADO *16 VECES*', 104, 300, 'anton', 'pop'),
    (29.15, 33.85, 'MÁS FUERTE QUE\nUNA *BALLENA AZUL*', 104, 330, 'anton', 'pop'),
    (31.20, 33.85, 'EL ANIMAL MÁS RUIDOSO QUE SE CONOCE', 40, 1620, 'mono', 'fade'),
    (33.95, 35.35, 'Y EMPEZARON LAS TEORÍAS…', 84, 330, 'anton', 'pop'),
    (35.40, 37.35, '¿UN *MONSTRUO MARINO*?', 110, 330, 'anton', 'slam'),
    (37.45, 40.15, 'LA RESPUESTA LLEGÓ\nAÑOS DESPUÉS', 92, 330, 'anton', 'pop'),
    (40.20, 40.95, '*HIELO*', 260, 900, 'anton', 'slam'),
    (41.05, 44.75, 'UN ICEBERG SE QUIEBRA\nY SE DESPRENDE', 96, 300, 'anton', 'pop'),
    (44.80, 47.35, 'UN *TERREMOTO DE HIELO*', 100, 1560, 'anton', 'slam'),
    (47.45, 49.55, 'EL MONSTRUO ERA\nUN *GLACIAR*', 120, 330, 'anton', 'pop'),
]
M.FLASH = [(35.40, 0.08, 255), (40.20, 0.12, 255), (44.80, 0.08, 255)]

def fondo_mar(t):
    f = np.zeros((H, W, 3), np.uint8)
    y = np.linspace(0, 1, H)[:, None]
    f[:] = (np.array([90, 50, 10], np.float32) * (1 - y) + np.array([20, 8, 2], np.float32) * y)[:, None, :].astype(np.uint8)
    rng = np.random.default_rng(3)
    for i in range(120):
        x = (rng.uniform(0, W) + 6 * math.sin(t + i)) % W; yy = (rng.uniform(0, H) - t * rng.uniform(4, 14)) % H
        cv2.circle(f, (int(x), int(yy)), int(rng.uniform(1, 3)), (150, 120, 80), -1, cv2.LINE_AA)
    return f

def diag_hidro(t, tl):
    fr = fondo_mar(t)
    # superficie y fondo
    cv2.line(fr, (0, 560), (W, 560), (200, 170, 120), 3, cv2.LINE_AA)
    floor = [(x, int(1700 + 40 * math.sin(x / 140))) for x in range(0, W + 20, 20)]
    cv2.fillPoly(fr, [np.array(floor + [(W, H), (0, H)], np.int32)], (30, 30, 35))
    # volcán submarino
    vol = np.array([[620, 1700], [760, 1430], [830, 1430], [980, 1700]], np.int32)
    cv2.fillPoly(fr, [vol], (40, 40, 50), cv2.LINE_AA)
    if int(t * 3) % 2 == 0: cv2.circle(fr, (795, 1420), 10, (60, 120, 255), -1, cv2.LINE_AA)
    # hidrófonos: anclados en el fondo, flotando a media agua
    for i, x in enumerate([200, 520, 880]):
        a = smooth((tl - 0.3 - i * 0.25) / 0.4)
        if a <= 0: continue
        cv2.line(fr, (x, 1700), (x, 1100), (180, 180, 180), 2, cv2.LINE_AA)
        def d(m, k): cv2.circle(m, (int(x * k), int(1100 * k)), int(18 * k), 255, -1, cv2.LINE_AA)
        glow_shape(fr, d, LIMA_BGR, a, 14)
        # ondas que escuchan
        r = int(40 + 120 * ((t * 0.8 + i * 0.3) % 1.0))
        cv2.circle(fr, (x, 1100), r, LIMA_BGR, 2, cv2.LINE_AA)
    if tl > 2.4: label(fr, 'MICRÓFONOS BAJO EL AGUA (HIDRÓFONOS)', W / 2, 1000, 38, smooth((tl - 2.4) / 0.3))
    return fr

def spectro(fr, t, tl, speed=1.0, y0=820, h=700, boom=True):
    """Espectrograma: tiempo hacia la derecha, frecuencia hacia arriba. El bloop sube en frecuencia."""
    cv2.rectangle(fr, (80, y0), (W - 80, y0 + h), (25, 18, 12), -1)
    rng = np.random.default_rng(int(t * 30) % 7)
    img = np.zeros((h // 4, (W - 160) // 4), np.float32)
    img += rng.random(img.shape).astype(np.float32) * 0.25
    head = min(1.0, tl / 2.5 * speed)
    cols = int(img.shape[1] * head)
    if boom:
        for c in range(cols):
            u = c / img.shape[1]
            if 0.2 < u < 0.85:
                f = int(img.shape[0] * (0.92 - 0.35 * (u - 0.2) / 0.65))
                img[max(0, f - 6):f + 6, c] += 0.9 * math.sin(math.pi * (u - 0.2) / 0.65)
    img[:, cols:] = 0
    img = cv2.GaussianBlur(img, (0, 0), 1.2)
    img = np.clip(img, 0, 1)
    col = cv2.applyColorMap((img * 255).astype(np.uint8), cv2.COLORMAP_INFERNO)
    col = cv2.resize(col, (W - 160, h), interpolation=cv2.INTER_LINEAR)
    fr[y0:y0 + h, 80:W - 80] = col
    label(fr, 'FRECUENCIA', 140, y0 - 30, 28, 1.0)
    label(fr, 'TIEMPO →', W - 170, y0 + h + 34, 28, 1.0)

def diag_espectro(t, tl):
    fr = fondo_mar(t)
    spectro(fr, t, tl)
    return fr

def diag_distancia(t, tl):
    fr = fondo_mar(t)
    a_, b_ = (220, 1250), (860, 1050)
    for p in (a_, b_):
        def d(m, k, p=p): cv2.circle(m, (int(p[0] * k), int(p[1] * k)), int(16 * k), 255, -1, cv2.LINE_AA)
        glow_shape(fr, d, LIMA_BGR, 1.0, 14)
    src = (540, 1650)
    for j in range(5):
        kj = ((tl * 0.6) - j * 0.18) % 1.0
        r = int(40 + 900 * kj)
        cv2.circle(fr, src, r, (220, 200, 160), max(1, int(6 * (1 - kj))), cv2.LINE_AA)
    k = smooth((tl - 0.8) / 0.8)
    cv2.line(fr, a_, (int(a_[0] + (b_[0] - a_[0]) * k), int(a_[1] + (b_[1] - a_[1]) * k)), (230, 230, 230), 3, cv2.LINE_AA)
    if tl > 2.5:
        v = 5000 * ease_out((tl - 2.5) / 0.9)
        paste_rgba(fr, text_rgba(f'*{int(v):,} KM*'.replace(',', '.'), 190, 'anton'), W / 2, 560, 1.0, smooth((tl - 2.5) / 0.1))
    label(fr, 'HIDRÓFONO', a_[0], a_[1] + 50, 32, 1.0); label(fr, 'HIDRÓFONO', b_[0], b_[1] + 50, 32, 1.0)
    return fr

def diag_blup(t, tl):
    fr = fondo_mar(t)
    # onda que se acelera: de grave lenta a corta y rápida
    acc = 1 + 15 * smooth((tl - 0.6) / 2.6)
    pts = []
    for i in range(0, 200):
        x = 80 + i * (W - 160) / 199
        ph = (i / 199) * 2 * math.pi * 1.5 * acc - t * 6
        env = 0.5 + 0.5 * math.sin(math.pi * i / 199)
        pts.append((x, 1150 + 160 * env * math.sin(ph)))
    cv2.polylines(fr, [np.array(pts, np.int32)], False, CIAN, 6, cv2.LINE_AA)
    paste_rgba(fr, text_rgba(f'×{int(round(acc))}', 120, 'anton'), W / 2, 1450, 1.0, smooth((tl - 0.6) / 0.3))
    if tl > 4.44:
        k = back_out((tl - 4.44) / 0.35)
        paste_rgba(fr, text_rgba('*BLUP!*', 260, 'anton'), W / 2, 820, 0.6 + 0.4 * k, min(1, (tl - 4.44) / 0.08))
    return fr

_orig = P4._seg_frame_orig
def seg_frame10(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'hidro': diag_hidro, 'espectro': diag_espectro, 'distancia': diag_distancia, 'blup': diag_blup}[d](t, tl)
        z = 1.0 + 0.04 * smooth(tl / max(1.0, b - a)) + 0.05 * (1 - ease_out(tl / 0.25))
        return M.cover(f, z), o
    return _orig(t)
M.seg_frame = seg_frame10

def overlays(fr, t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b and o.get('ilus'):
            label(fr, 'IMAGEN ILUSTRATIVA', W - 230, H - 70, 26, 0.7)
    if 4.6 <= t < 6.3:
        a = min(1, (t - 4.6) / 0.1) * min(1, (6.3 - t) / 0.15)
        paste_rgba(fr, text_rgba('*1997*', 260, 'anton'), W / 2, 900, 0.9 + 0.1 * back_out((t - 4.6) / 0.3), a)
    # grieta en el hielo al «se quiebra»
    if 41.9 <= t < 47.4:
        a = min(1, (t - 41.9) / 0.2) * min(1, (47.4 - t) / 0.2)
        k = smooth((t - 41.9) / 0.7)
        pts = [(540, 700), (600, 860), (560, 1000), (640, 1180), (600, 1330), (690, 1500)]
        n = max(2, int(len(pts) * k))
        lay = fr.copy(); cv2.polylines(lay, [np.array(pts[:n], np.int32)], False, CIAN, 7, cv2.LINE_AA)
        fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)

M.counters = overlays

if __name__ == '__main__':
    tag = 's10'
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
