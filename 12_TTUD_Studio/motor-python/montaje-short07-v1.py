# TTUD · Short 07 «Un rayo está más caliente que el Sol» — montaje (sistema rápido)
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c07/'; E = '/tmp/ttd/esc/'
M.DUR = 51.6
M.N = int(round(M.DUR * FPS))
NAR = (40, 140, 255)

M.GR.update({
    'tormenta2': dict(sat=0.8, tint=(0.95, 0.97, 1.08), gamma=0.95, gain=1.0),
    'sol':       dict(sat=1.05, tint=(1.0, 1.0, 1.0), gamma=1.0, gain=1.0),
    'gris':      dict(sat=0.6, tint=(0.95, 0.98, 1.05), gamma=0.9, gain=0.85),
})

M.SEG = [
    (0.00, 2.65, C + 'h226276.mp4', 0.0, 1.0, {'g': 'tormenta2', 'z': (1.0, 1.08), 'cx': (0.45, 0.45)}),
    (2.65, 3.25, C + 'h176918.mp4', 1.0, 1.0, {'z': (1.0, 1.04), 'cx': (0.30, 0.30)}),
    (3.25, 9.05, C + 'h160401.mp4', 1.0, 1.0, {'g': 'sol', 'z': (1.0, 1.18)}),
    (9.05, 15.25, C + 'h226276.mp4', 8.0, 1.0, {'g': 'tormenta2', 'z': (1.0, 1.10), 'cx': (0.45, 0.48)}),
    (15.25, 17.10, None, 0, 0, {'diag': 'x5'}),
    (17.10, 21.60, C + 'h41713.mp4', 0.2, 1.0, {'z': (1.0, 1.08), 'cx': (0.58, 0.58)}),
    (21.60, 29.05, C + 'h222308.mp4', 0.0, 0.7, {'g': 'gris', 'z': (1.0, 1.10), 'cx': (0.52, 0.52)}),
    (29.05, 34.70, C + 'h160401.mp4', 9.0, 1.0, {'g': 'sol', 'z': (1.1, 1.25)}),
    (34.70, 38.40, C + 'h176918.mp4', 3.0, 1.0, {'z': (1.0, 1.06), 'cx': (0.32, 0.30)}),
    (38.40, 43.90, E + 'esc01.mp4', 0.3, 1.0, {'z': (1.0, 1.10)}),
    (43.90, 47.60, None, 0, 0, {'diag': 'nucleo'}),
    (47.60, 51.60, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.40, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.45, 5.35, '¿QUÉ ESTÁ MÁS *CALIENTE*?', 100, 330, 'anton', 'pop'),
    (2.70, 5.35, 'UN *RAYO*…', 130, 1450, 'anton', 'slam'),
    (3.65, 5.35, '…O EL *SOL*', 130, 1610, 'anton', 'slam'),
    (5.45, 9.00, 'LA SUPERFICIE DEL SOL', 92, 330, 'anton', 'pop'),
    (9.10, 15.20, 'UN *RAYO* CALIENTA EL AIRE\nEN UNA FRACCIÓN DE SEGUNDO', 84, 330, 'anton', 'pop'),
    (17.15, 21.55, 'ESO EXPLICA…', 110, 330, 'anton', 'pop'),
    (20.40, 21.55, 'EL *TRUENO*', 170, 520, 'anton', 'slam'),
    (21.65, 26.40, 'EL AIRE SE EXPANDE\n*DE GOLPE*', 110, 330, 'anton', 'pop'),
    (25.10, 26.40, 'COMO UNA *EXPLOSIÓN*', 90, 1560, 'anton', 'slam'),
    (26.45, 29.00, 'ESA ONDA\nES EL *RUIDO*', 120, 330, 'anton', 'pop'),
    (29.10, 30.00, '*OJO:*', 190, 330, 'anton', 'slam'),
    (30.05, 34.65, 'EL RAYO: MÁS *CALIENTE*', 92, 300, 'anton', 'pop'),
    (31.90, 34.65, 'EL SOL: MUCHÍSIMA\nMÁS *ENERGÍA*', 100, 1520, 'anton', 'pop'),
    (34.75, 38.35, 'UN HILO DE\n*POCOS CENTÍMETROS*', 104, 330, 'anton', 'pop'),
    (36.80, 38.35, 'QUE DURA UN *INSTANTE*', 84, 1600, 'anton', 'pop'),
    (38.45, 43.85, 'UNA BOLA *GIGANTE*', 110, 300, 'anton', 'pop'),
    (40.40, 43.85, 'QUE BRILLA HACE\n*MILES DE MILLONES DE AÑOS*', 78, 1560, 'anton', 'pop'),
    (43.95, 47.55, 'Y EN SU *NÚCLEO*…', 120, 330, 'anton', 'pop'),
]
M.FLASH = [(0.47, 0.10, 255), (2.66, 0.12, 255), (13.55, 0.15, 255), (17.12, 0.08, 255), (20.42, 0.12, 255), (25.10, 0.10, 255), (29.06, 0.08, 255)]

def fondo(t):
    return P4.starfield(t).copy()

def diag_x5(t, tl):
    fr = fondo(t)
    base = 1600; bw = 220
    # Sol: 5.500 °C (1 unidad) — Rayo: 30.000 °C (~5,5 unidades)
    k = ease_out(tl / 0.9)
    u = 190
    hs, hr = u * 1.0 * k, u * 5.45 * k
    xs, xr = W / 2 - 220, W / 2 + 220
    cv2.rectangle(fr, (int(xs - bw / 2), int(base - hs)), (int(xs + bw / 2), base), NAR, -1, cv2.LINE_AA)
    cv2.rectangle(fr, (int(xr - bw / 2), int(base - hr)), (int(xr + bw / 2), base), LIMA_BGR, -1, cv2.LINE_AA)
    label(fr, 'SOL (SUPERFICIE)', xs, base + 50, 34, 1.0)
    label(fr, 'RAYO', xr, base + 50, 34, 1.0)
    paste_rgba(fr, text_rgba('5.500 °C', 64, 'anton'), xs, base - hs - 50, 1.0, smooth(tl / 0.4))
    paste_rgba(fr, text_rgba('*30.000 °C*', 64, 'anton'), xr, base - hr - 50, 1.0, smooth(tl / 0.4))
    if tl > 0.2:
        paste_rgba(fr, text_rgba('*5 VECES* MÁS', 150, 'anton'), W / 2, 330, 0.9 + 0.1 * back_out((tl - 0.2) / 0.3), smooth((tl - 0.2) / 0.12))
    return fr

def diag_nucleo(t, tl):
    fr = fondo(t); cx, cy = W / 2, 1000
    R = 420
    def disk(m, k): cv2.circle(m, (int(cx * k), int(cy * k)), int(R * k), 255, -1, cv2.LINE_AA)
    glow_shape(fr, disk, (30, 110, 240), 1.0, 40)
    # corte: cuarto abierto mostrando capas
    k = ease_out(tl / 0.8)
    for r, col in [(R * 0.78, (40, 150, 255)), (R * 0.5, (80, 200, 255)), (R * 0.26, (210, 250, 255))]:
        cv2.ellipse(fr, (int(cx), int(cy)), (int(r), int(r)), 0, -90, -90 + 90 * k, col, -1, cv2.LINE_AA)
    def core(m, kk): cv2.circle(m, (int(cx * kk), int(cy * kk)), int(R * 0.2 * kk), 255, -1, cv2.LINE_AA)
    glow_shape(fr, core, (230, 255, 255), smooth((tl - 0.5) / 0.4), 50)
    if tl > 0.6:
        a = smooth((tl - 0.6) / 0.3)
        cv2.line(fr, (int(cx), int(cy)), (int(cx + 300), int(cy - 380)), (255, 255, 255), 3, cv2.LINE_AA)
        label(fr, 'NÚCLEO', cx + 330, cy - 420, 44, a)
    return fr

_orig = P4._seg_frame_orig
def seg_frame7(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    if o.get('diag'):
        tl = t - a; f = (diag_x5 if o['diag'] == 'x5' else diag_nucleo)(t, tl)
        z = 1.0 + 0.05 * (1 - ease_out(tl / 0.25))
        return (M.cover(f, z) if z > 1.001 else f), o
    return _orig(t)
M.seg_frame = seg_frame7

def temp(fr, t, t0, t1, v1, y, fmt=None, lab=None):
    if not (t0 <= t < t1): return
    a = min(1, (t - t0) / 0.1) * min(1, (t1 - t) / 0.15)
    v = v1 * ease_out((t - t0) / 1.0)
    s = f'{int(v):,}'.replace(',', '.')
    paste_rgba(fr, text_rgba(f'*{s} °C*', 190 if v1 < 1e6 else 150, 'anton'), W / 2, y, 1.0, a)
    if lab: label(fr, lab, W / 2, y + 150, 40, a)

def overlays(fr, t):
    temp(fr, t, 6.3, 9.05, 5500, 1500, lab='SUPERFICIE DEL SOL')
    temp(fr, t, 13.55, 15.25, 30000, 1500, lab='EL AIRE QUE ATRAVIESA EL RAYO')
    temp(fr, t, 45.3, 47.6, 15000000, 1500, lab='NÚCLEO DEL SOL')
    # onda expansiva desde el canal del rayo
    if 22.2 <= t < 29.05:
        cx = W / 2 + 20
        a = min(1, (t - 22.2) / 0.2) * min(1, (29.05 - t) / 0.2)
        lay = fr.copy()
        pts = np.array([[cx - 20, 650], [cx + 25, 820], [cx - 15, 980], [cx + 30, 1150], [cx - 5, 1330], [cx + 20, 1500]], np.int32)
        cv2.polylines(lay, [pts], False, (255, 245, 230), 6, cv2.LINE_AA)
        for j in range(4):
            kj = ((t - 22.4) * 0.9 - j * 0.25) % 1.0
            r = int(30 + 420 * ease_out(kj))
            cv2.ellipse(lay, (int(cx), 1080), (r, int(r * 1.6)), 0, 0, 360, (230, 240, 255), max(1, int(8 * (1 - kj))), cv2.LINE_AA)
        fr[:] = cv2.addWeighted(fr, 1 - 0.85 * a, lay, 0.85 * a, 0)

M.counters = overlays

if __name__ == '__main__':
    tag = 's7'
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
