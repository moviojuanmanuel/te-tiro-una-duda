# TTUD · Short 09 «¿El Triángulo de las Bermudas se traga barcos?» — montaje (sistema rápido)
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c09/'; C4 = '/tmp/ttd/c04/'
M.DUR = 55.7
M.N = int(round(M.DUR * FPS))

M.GR.update({
    'mar_osc': dict(sat=0.6, tint=(0.88, 0.97, 1.1), gamma=0.82, gain=0.75),
    'mar':     dict(sat=0.9, tint=(0.95, 1.0, 1.05), gamma=0.95, gain=0.9),
    'viejo':   dict(sat=0.35, tint=(1.05, 1.0, 0.9), gamma=0.9, gain=0.9),
})

M.SEG = [
    (0.00, 5.05, C + 'h311.mp4', 1.0, 1.0, {'g': 'mar_osc', 'z': (1.0, 1.10)}),
    (5.05, 13.60, None, 0, 0, {'diag': 'mapa'}),
    (13.60, 19.20, C + 'h364165.mp4', 1.0, 1.0, {'g': 'viejo', 'z': (1.0, 1.08), 'ilus': True}),
    (19.20, 23.20, C + 'h176024.mp4', 1.0, 1.0, {'g': 'viejo', 'z': (1.0, 1.10)}),
    (23.20, 31.20, None, 0, 0, {'diag': 'trafico'}),
    (31.20, 34.50, C + 'h344380.mp4', 2.0, 1.0, {'g': 'mar', 'z': (1.0, 1.08)}),
    (34.50, 39.20, C4 + 'h98724.mp4', 0.5, 1.0, {'g': 'mar_osc', 'z': (1.0, 1.08)}),
    (39.20, 43.70, C + 'h65562.mp4', 1.0, 1.0, {'g': 'mar', 'z': (1.0, 1.08)}),
    (43.70, 47.80, None, 0, 0, {'diag': 'mapa2'}),
    (47.80, 51.70, C + 'h344380.mp4', 8.0, 1.0, {'g': 'mar', 'z': (1.0, 1.10)}),
    (51.70, 55.70, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.38, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.42, 5.00, '¿EL TRIÁNGULO\nDE LAS *BERMUDAS*', 110, 330, 'anton', 'pop'),
    (2.96, 5.00, 'SE TRAGA\n*BARCOS Y AVIONES*?', 110, 1520, 'anton', 'slam'),
    (9.40, 13.55, 'LA LEYENDA: DESAPARECEN\n*SIN DEJAR RASTRO*', 84, 300, 'anton', 'pop'),
    (13.65, 19.15, 'EL CASO MÁS FAMOSO', 92, 300, 'anton', 'pop'),
    (17.00, 19.15, '5 AVIONES DE LA MARINA\nDE ESTADOS UNIDOS', 76, 1520, 'anton', 'pop'),
    (19.25, 23.15, 'EL *VUELO 19*', 140, 330, 'anton', 'slam'),
    (21.45, 23.15, 'NUNCA LOS *ENCONTRARON*', 88, 1560, 'anton', 'pop'),
    (23.25, 24.55, 'PERO HAY UN *DETALLE*', 104, 300, 'anton', 'slam'),
    (24.60, 31.15, 'UNA DE LAS ZONAS\nMÁS *NAVEGADAS* DEL MUNDO', 84, 300, 'anton', 'pop'),
    (31.25, 34.45, 'MÁS BARCOS =\nMÁS *ACCIDENTES*', 120, 330, 'anton', 'pop'),
    (34.55, 39.15, 'GUARDIA COSTERA\nDE ESTADOS UNIDOS:', 84, 300, 'anton', 'pop'),
    (36.50, 39.15, 'SOLO CAUSAS\n*FÍSICAS*', 120, 1500, 'anton', 'slam'),
    (39.25, 43.65, "LLOYD'S DE LONDRES", 96, 300, 'anton', 'pop'),
    (40.80, 43.65, 'NO LES COBRA *MÁS*', 110, 1520, 'anton', 'slam'),
    (43.75, 47.75, 'NO ES MÁS *PELIGROSO*\nQUE OTRAS PARTES DEL OCÉANO', 80, 300, 'anton', 'pop'),
    (47.85, 51.65, 'EL VERDADERO MISTERIO:\n¿POR QUÉ LA LEYENDA\n*SIGUE VIVA*?', 88, 330, 'anton', 'pop'),
]
M.FLASH = [(2.96, 0.10, 255), (15.20, 0.10, 255), (19.22, 0.08, 255), (23.30, 0.10, 255), (36.50, 0.08, 255), (40.80, 0.08, 255)]

# ------------------------------------------------------------- mapa estilizado (sin datos de mapas: puntos por lat/lon)
def proj(lat, lon):  # caja: lat 12..38, lon -88..-58
    x = 90 + (lon + 88) / 30 * 900
    y = 520 + (38 - lat) / 26 * 1150
    return x, y
PTS = {'FLORIDA': (25.8, -80.2), 'BERMUDAS': (32.3, -64.8), 'PUERTO RICO': (18.4, -66.1)}
_base = None
def mapa_base():
    global _base
    if _base is None:
        f = np.zeros((H, W, 3), np.uint8)
        y = np.linspace(0, 1, H)[:, None]
        f[:] = (np.array([70, 38, 12], np.float32) * (1 - y) + np.array([40, 20, 8], np.float32) * y)[:, None, :].astype(np.uint8)
        for gx in range(0, W, 90): cv2.line(f, (gx, 0), (gx, H), (90, 55, 25), 1, cv2.LINE_AA)
        for gy in range(0, H, 90): cv2.line(f, (0, gy), (W, gy), (90, 55, 25), 1, cv2.LINE_AA)
        # costa de Florida (silueta aproximada)
        fl = [proj(31, -88), proj(30.4, -84), proj(29.7, -83.4), proj(28, -82.7), proj(26.5, -82), proj(25.1, -81.1), proj(25.3, -80.3), proj(27, -80.05), proj(29, -80.9), proj(30.7, -81.4), proj(31, -81.2), proj(31, -88)]
        cv2.fillPoly(f, [np.array(fl, np.int32)], (40, 70, 60), cv2.LINE_AA)
        # Cuba y La Española (simplificadas) y Puerto Rico
        cu = [proj(21.9, -84.9), proj(22.9, -83), proj(23.2, -80.5), proj(21.8, -77.5), proj(20.3, -74.2), proj(19.9, -75.5), proj(20.6, -77.6), proj(21.6, -79.8), proj(21.9, -84.9)]
        es = [proj(19.9, -72.8), proj(19.7, -70.0), proj(18.6, -68.4), proj(18.2, -71.3), proj(18.0, -74.4), proj(18.6, -74.3), proj(19.9, -72.8)]
        pr = [proj(18.5, -67.2), proj(18.45, -65.6), proj(18.0, -65.8), proj(18.0, -67.2), proj(18.5, -67.2)]
        for poly in (cu, es, pr): cv2.fillPoly(f, [np.array(poly, np.int32)], (40, 70, 60), cv2.LINE_AA)
        _base = f
    return _base

def tri(fr, tl, starts, alpha=1.0, fill=0.0):
    names = list(PTS)
    pts = [proj(*PTS[n]) for n in names]
    for i, n in enumerate(names):
        if tl < starts[i]: continue
        a = smooth((tl - starts[i]) / 0.3) * alpha
        x, y = pts[i]
        def d(m, k): cv2.circle(m, (int(x * k), int(y * k)), int(14 * k), 255, -1, cv2.LINE_AA)
        glow_shape(fr, d, LIMA_BGR, a, 16)
        dy = -50 if n != 'PUERTO RICO' else 60
        label(fr, n, x + (0 if n != 'BERMUDAS' else -40), y + dy, 40, a)
    lay = fr.copy()
    for i in range(3):
        if tl < starts[(i + 1) % 3] + 0.1 or tl < starts[i]: continue
        k = min(1, (tl - max(starts[i], starts[(i + 1) % 3])) / 0.5)
        p, q = np.array(pts[i]), np.array(pts[(i + 1) % 3])
        e = p + (q - p) * k
        cv2.line(lay, tuple(p.astype(int)), tuple(e.astype(int)), LIMA_BGR, 6, cv2.LINE_AA)
    if fill > 0:
        ov = lay.copy(); cv2.fillPoly(ov, [np.array(pts, np.int32)], ROJO_BGR, cv2.LINE_AA)
        lay = cv2.addWeighted(lay, 1 - 0.3 * fill, ov, 0.3 * fill, 0)
    fr[:] = cv2.addWeighted(fr, 1 - alpha, lay, alpha, 0)

def diag_mapa(t, tl):
    fr = mapa_base().copy()
    tri(fr, tl, [1.55, 2.45, 3.2], 1.0, smooth((tl - 4.3) / 0.6))
    return fr

def diag_trafico(t, tl):
    fr = mapa_base().copy()
    tri(fr, 9, [0, 0, 0], 0.5)
    rng = np.random.default_rng(9)
    n = int(160 * smooth((tl - 1.2) / 1.2))
    for i in range(160):
        if i >= n: break
        a0 = rng.uniform(0, 6.28); sp = rng.uniform(25, 70)
        x0, y0 = rng.uniform(60, W - 60), rng.uniform(520, 1700)
        x = (x0 + math.cos(a0) * sp * t) % W; y = 520 + ((y0 - 520 + math.sin(a0) * sp * t) % 1180)
        cv2.circle(fr, (int(x), int(y)), 5, (230, 230, 230), -1, cv2.LINE_AA)
    # corriente del Golfo: flechas que fluyen pegadas a la costa hacia el noreste
    if tl > 5.1:
        a = smooth((tl - 5.1) / 0.4)
        path = [proj(23.8, -83), proj(24.3, -80.6), proj(25.6, -79.4), proj(28, -79.5), proj(31, -79.2), proj(34, -75.5), proj(36.5, -70)]
        lay = fr.copy()
        cv2.polylines(lay, [np.array(path, np.int32)], False, (60, 140, 255), 26, cv2.LINE_AA)
        for j in range(8):
            u = ((t * 0.35) + j / 8) % 1.0
            L = len(path) - 1; s = u * L; i0 = int(s); fr0 = s - i0
            p = np.array(path[i0]) + (np.array(path[min(L, i0 + 1)]) - np.array(path[i0])) * fr0
            cv2.circle(lay, tuple(p.astype(int)), 9, (200, 240, 255), -1, cv2.LINE_AA)
        fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)
        label(fr, 'CORRIENTE DEL GOLFO', proj(31, -79)[0] + 220, proj(31, -79)[1], 34, a)
    if 3.5 < tl < 5.1:
        a = smooth((tl - 3.5) / 0.3) * (1 - smooth((tl - 4.8) / 0.3))
        label(fr, 'TORMENTAS TROPICALES', W / 2, 1750, 44, a)
    return fr

def diag_mapa2(t, tl):
    fr = mapa_base().copy()
    tri(fr, 9, [0, 0, 0], 1.0 - 0.6 * smooth(tl / 2.0), 0.0)
    return fr

_orig = P4._seg_frame_orig
def seg_frame9(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'mapa': diag_mapa, 'trafico': diag_trafico, 'mapa2': diag_mapa2}[d](t, tl)
        z = 1.0 + 0.04 * smooth(tl / max(1.0, b - a)) + 0.05 * (1 - ease_out(tl / 0.25))
        return M.cover(f, z), o
    return _orig(t)
M.seg_frame = seg_frame9

def overlays(fr, t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b and o.get('ilus'):
            label(fr, 'IMAGEN ILUSTRATIVA', W - 230, H - 70, 26, 0.7)
    if 15.2 <= t < 17.0:
        a = min(1, (t - 15.2) / 0.1) * min(1, (17.0 - t) / 0.15)
        paste_rgba(fr, text_rgba('*1945*', 240, 'anton'), W / 2, 960, 0.9 + 0.1 * back_out((t - 15.2) / 0.3), a)

M.counters = overlays

if __name__ == '__main__':
    tag = 's9'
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
