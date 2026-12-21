# TTUD · Short 08 «La señal Wow!» — montaje (sistema rápido)
import sys, math, subprocess, functools
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c08/'; WD = '/tmp/ttd/work/'
M.DUR = 51.4
M.N = int(round(M.DUR * FPS))

M.GR.update({
    'noche':  dict(sat=0.7, tint=(0.8, 0.9, 1.15), lift=-0.02, gamma=0.8, gain=0.6),
    'cielo':  dict(sat=1.0, tint=(0.95, 0.97, 1.05), gamma=0.95, gain=0.95),
    'neb':    dict(sat=1.0, tint=(1.0, 1.0, 1.0), gamma=1.0, gain=1.0),
})

M.SEG = [
    (0.00, 4.35, C + 'h174750.mp4', 0.0, 1.0, {'g': 'cielo', 'z': (1.0, 1.10), 'cx': (0.45, 0.48)}),
    (4.35, 7.55, None, 0, 0, {'diag': 'fecha'}),
    (7.55, 12.10, C + 'h42065.mp4', 1.0, 1.0, {'g': 'noche', 'z': (1.0, 1.08), 'cx': (0.55, 0.55), 'ilus': True}),
    (12.10, 15.00, C + 'h141810.mp4', 2.0, 1.0, {'g': 'neb', 'z': (1.0, 1.12)}),
    (15.00, 20.50, C + 'h60027.mp4', 1.0, 1.0, {'g': 'noche', 'z': (1.0, 1.08), 'cx': (0.42, 0.42), 'ilus': True}),
    (20.50, 30.60, None, 0, 0, {'diag': 'papel'}),
    (30.60, 34.25, C + 'h40038.mp4', 2.0, 1.0, {'g': 'noche', 'z': (1.0, 1.08), 'cx': (0.42, 0.42), 'ilus': True}),
    (34.25, 36.00, C + 'h6044.mp4', 3.0, 1.0, {'g': 'neb', 'z': (1.0, 1.10)}),
    (36.00, 43.55, C + 'h71702.mp4', 2.0, 1.0, {'g': 'neb', 'z': (1.0, 1.10), 'cx': (0.30, 0.34)}),
    (43.55, 47.40, C + 'h174750.mp4', 3.0, 1.0, {'g': 'cielo', 'z': (1.05, 1.15), 'cx': (0.55, 0.52)}),
    (47.40, 51.40, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.35, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.40, 4.30, '¿Y SI UNA VEZ RECIBIMOS\nUN *MENSAJE DEL ESPACIO*?', 92, 330, 'anton', 'pop'),
    (7.60, 12.05, 'UN *RADIOTELESCOPIO*', 110, 330, 'anton', 'pop'),
    (8.70, 12.05, 'UNIVERSIDAD ESTATAL DE OHIO', 44, 450, 'mono', 'fade'),
    (10.00, 12.05, 'CAPTÓ UNA SEÑAL\n*MUY FUERTE*', 100, 1260, 'anton', 'pop'),
    (12.15, 14.95, 'DESDE LA ZONA DE\n*SAGITARIO*', 104, 330, 'anton', 'pop'),
    (15.05, 20.45, 'DURÓ', 110, 330, 'anton', 'pop'),
    (17.25, 20.45, 'LO QUE LA ANTENA PODÍA\nMIRAR ESE PUNTO DEL CIELO', 70, 1560, 'anton', 'pop'),
    (20.55, 22.05, 'DÍAS DESPUÉS…', 110, 250, 'anton', 'pop'),
    (22.10, 26.90, 'EL ASTRÓNOMO *JERRY EHMAN*\nREVISÓ LA IMPRESIÓN', 76, 250, 'anton', 'pop'),
    (29.00, 30.55, 'LA SEÑAL *WOW!*', 130, 250, 'anton', 'slam'),
    (30.65, 34.20, 'LA BUSCARON\n*UNA Y OTRA VEZ*', 104, 330, 'anton', 'pop'),
    (32.50, 34.20, 'NUNCA MÁS *APARECIÓ*', 92, 1560, 'anton', 'slam'),
    (34.30, 35.95, '¿ERAN\n*EXTRATERRESTRES*?', 130, 880, 'anton', 'slam'),
    (36.05, 39.45, '*2024*: UNA EXPLICACIÓN\nNATURAL', 96, 300, 'anton', 'pop'),
    (39.50, 41.65, 'UNA NUBE DE *HIDRÓGENO*', 92, 300, 'anton', 'pop'),
    (41.70, 43.50, 'ILUMINADA POR UN\n*ESTALLIDO LEJANO*', 92, 300, 'anton', 'pop'),
    (43.60, 45.20, 'NO TODOS ESTÁN\nCONVENCIDOS', 104, 330, 'anton', 'pop'),
    (45.20, 47.35, 'EL MISTERIO\nSIGUE *ABIERTO*', 130, 330, 'anton', 'slam'),
]
M.FLASH = [(10.6, 0.10, 255), (27.44, 0.08, 255), (34.30, 0.10, 255), (40.95, 0.15, 255)]

# --------------------------------------------------------------- fecha
def diag_fecha(t, tl):
    fr = P4.starfield(t).copy()
    s = '15 · 08 · 1977'
    n = int(min(len(s), max(0, (tl - 0.35) / 0.07)))
    if n:
        paste_rgba(fr, text_rgba('*' + s[:n] + '*', 130, 'anton'), W / 2, 900, 1.0, 1.0)
    if tl > 0.2 and int(tl * 2.5) % 2 == 0 and n < len(s):
        cv2.rectangle(fr, (W // 2 - 10 + n * 28, 840), (W // 2 + 6 + n * 28, 960), (255, 255, 255), -1)
    label(fr, 'AGOSTO DE 1977', W / 2, 1050, 44, smooth((tl - 1.2) / 0.4))
    return fr

# --------------------------------------------------------------- la impresión
PW, PH = 1080, 2600
COLS = 14; CW = 62; X0 = 120; ROW = 58; YR0 = 200
WOW_COL = 9; WOW_ROW0 = 20
@functools.lru_cache(maxsize=1)
def papel():
    img = Image.new('RGB', (PW, PH), (236, 238, 226)); d = ImageDraw.Draw(img)
    for y in range(0, PH, ROW * 2):  # bandas verdes del papel continuo
        d.rectangle([60, y, PW - 60, y + ROW], fill=(214, 232, 210))
    for y in range(30, PH, 72):  # agujeros del arrastre
        d.ellipse([18, y, 40, y + 22], fill=(40, 40, 40)); d.ellipse([PW - 40, y, PW - 18, y + 22], fill=(40, 40, 40))
    f = ImageFont.truetype(WD + 'CourierPrime-Bold.ttf', 44)
    rng = np.random.default_rng(1977)
    wow = '6EQUJ5'
    for r in range(int((PH - YR0) / ROW)):
        y = YR0 + r * ROW + 4
        for c in range(COLS):
            if c == WOW_COL and WOW_ROW0 <= r < WOW_ROW0 + 6:
                ch = wow[r - WOW_ROW0]
            else:
                v = rng.random()
                ch = ' ' if v < 0.42 else ('1' if v < 0.86 else ('2' if v < 0.96 else '3'))
            d.text((X0 + c * CW, y), ch, font=f, fill=(55, 55, 60))
    return np.array(img)[..., ::-1].copy()

_caveat = {}
def caveat(s, size):
    if (s, size) not in _caveat:
        f = ImageFont.truetype(WD + 'Caveat.ttf', size)
        try: f.set_variation_by_axes([700])
        except Exception: pass
        tw = int(f.getlength(s) + 40); img = Image.new('RGBA', (tw, int(size * 1.4)), (0, 0, 0, 0))
        ImageDraw.Draw(img).text((20, 0), s, font=f, fill=(200, 30, 30, 255))
        _caveat[(s, size)] = np.array(img)
    return _caveat[(s, size)]

def diag_papel(t, tl):
    pap = papel()
    # el papel sube despacio; a partir de 24,5 s se acerca a la columna de la señal
    off = 300 + tl * 22
    zc = 1.0 + 0.55 * smooth((t - 23.6) / 1.4)
    cy_col = YR0 + (WOW_ROW0 + 3) * ROW - off
    cx_col = X0 + WOW_COL * CW + 14
    # encuadre: centro (cx, cy) del papel a mostrar en el medio de la pantalla
    k = smooth((t - 23.6) / 1.4)
    cx = PW / 2 + (cx_col - 120 - PW / 2) * k
    cy = H / 2 + 120 + (cy_col - H / 2 - 120) * k + off * 0
    Mx = np.float32([[zc, 0, W / 2 - cx * zc], [0, zc, (H / 2 + 120) - (cy + off) * zc + off * zc - off * zc]])
    # transform: punto del papel (px, py) → pantalla; py en coordenadas del papel desplazado (py - off)
    Mx = np.float32([[zc, 0, W / 2 - cx * zc], [0, zc, (H / 2 + 120) - cy * zc - off * zc]])
    fr = cv2.warpAffine(pap, Mx, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(20, 20, 24))
    def P(px, py):  # coordenadas del papel → pantalla
        return int(Mx[0, 0] * px + Mx[0, 2]), int(Mx[1, 1] * py + Mx[1, 2])
    # círculo rojo dibujado a mano (encierra 6EQUJ5)
    if t > 24.9:
        u = min(1, (t - 24.9) / 0.9)
        x0, y0 = P(X0 + WOW_COL * CW + 13, YR0 + WOW_ROW0 * ROW + 3 * ROW + 2)
        rx, ry = int(52 * zc), int(ROW * 3.6 * zc)
        pts = []
        for i in range(int(90 * u) + 1):
            th = -math.pi / 2 + 2 * math.pi * 1.06 * i / 90
            wob = 1 + 0.04 * math.sin(th * 3)
            pts.append((x0 + rx * wob * math.cos(th), y0 + ry * wob * math.sin(th)))
        if len(pts) > 1:
            cv2.polylines(fr, [np.array(pts, np.int32)], False, (40, 40, 200), max(3, int(5 * zc)), cv2.LINE_AA)
    # «Wow!» escrito al costado
    if t > 27.2:
        a = min(1, (t - 27.2) / 0.25)
        x0, y0 = P(X0 + WOW_COL * CW - 150, YR0 + WOW_ROW0 * ROW + 3 * ROW)
        paste_rgba(fr, caveat('Wow!', 120), x0, y0, zc * (0.9 + 0.1 * back_out((t - 27.2) / 0.3)), a)
    # papel envejecido + viñeta
    fr = M.grade(fr, sat=0.8, tint=(1.02, 1.0, 0.94), gamma=0.95, gain=0.95)
    return fr

# --------------------------------------------------------------- superposiciones
def waveform(fr, t, t0, t1, ypos=1520, spike_t=None, flat=False):
    if not (t0 <= t < t1): return
    a = min(1, (t - t0) / 0.2) * min(1, (t1 - t) / 0.2)
    lay = fr.copy(); rng = np.random.default_rng(int(t * 30))
    pts = []
    for i in range(0, 120):
        x = 80 + i * 7.7
        n = 0 if flat else rng.normal(0, 9)
        if spike_t is not None and t > spike_t:
            g = math.exp(-((i - 60) / 6) ** 2) * min(1, (t - spike_t) / 0.15) * 260
            n -= g
        pts.append((x, ypos + n))
    cv2.polylines(lay, [np.array(pts, np.int32)], False, LIMA_BGR if not flat else (150, 150, 150), 5, cv2.LINE_AA)
    fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)

def overlays(fr, t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b and o.get('ilus'):
            label(fr, 'IMAGEN ILUSTRATIVA', W - 230, H - 70, 26, 0.7)
    waveform(fr, t, 9.8, 12.1, 1600, spike_t=10.6)
    # mira sobre Sagitario
    if 12.4 <= t < 15.0:
        a = min(1, (t - 12.4) / 0.2) * min(1, (15.0 - t) / 0.2)
        r = int(150 - 40 * ease_out((t - 12.4) / 0.6)); c = (W // 2, 1200)
        lay = fr.copy()
        cv2.circle(lay, c, r, LIMA_BGR, 4, cv2.LINE_AA)
        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            cv2.line(lay, (c[0] + dx * (r + 10), c[1] + dy * (r + 10)), (c[0] + dx * (r + 60), c[1] + dy * (r + 60)), LIMA_BGR, 4, cv2.LINE_AA)
        fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)
    # 72 segundos
    if 15.3 <= t < 20.5:
        a = min(1, (t - 15.3) / 0.15) * min(1, (20.5 - t) / 0.2)
        v = 72 * ease_out((t - 15.3) / 1.6)
        c = (W // 2, 1000); R = 230
        lay = fr.copy()
        cv2.circle(lay, c, R, (80, 80, 80), 14, cv2.LINE_AA)
        cv2.ellipse(lay, c, (R, R), -90, 0, 360 * v / 72, LIMA_BGR, 14, cv2.LINE_AA)
        fr[:] = cv2.addWeighted(fr, 1 - a, lay, a, 0)
        paste_rgba(fr, text_rgba(f'*{int(v)}*', 200, 'anton'), c[0], c[1] - 10, 1.0, a)
        label(fr, 'SEGUNDOS', c[0], c[1] + 300, 44, a)
    waveform(fr, t, 31.2, 34.25, 1350, flat=True)
    # estallido lejano → la nube se ilumina
    if 40.3 <= t < 43.55:
        a = min(1, (t - 40.3) / 0.2) * min(1, (43.55 - t) / 0.2)
        sx, sy = W - 120, 760; cx, cy = 360, 1250
        def star(m, k): cv2.circle(m, (int(sx * k), int(sy * k)), int(16 * k), 255, -1, cv2.LINE_AA)
        glow_shape(fr, star, (255, 230, 200), a, 30)
        u = min(1, (t - 40.4) / 0.6)
        if u < 1:
            px, py = sx + (cx - sx) * u, sy + (cy - sy) * u
            cv2.line(fr, (int(sx), int(sy)), (int(px), int(py)), (255, 240, 220), 4, cv2.LINE_AA)
        if t > 40.95:
            k = smooth((t - 40.95) / 0.5) * a
            m = np.zeros((H // 4, W // 4), np.float32)
            cv2.ellipse(m, (int(cx / 4), int(cy / 4)), (65, 45), 0, 0, 360, 1.0, -1)
            m = cv2.GaussianBlur(m, (0, 0), 14); m = cv2.resize(m, (W, H))[..., None] * k
            f32 = fr.astype(np.float32)
            fr[:] = np.clip(f32 + m * (f32 * 1.6 + np.array([90, 70, 60], np.float32)), 0, 255).astype(np.uint8)
            label(fr, 'NUBE DE HIDRÓGENO', cx, cy + 210, 36, k)
        label(fr, 'ESTALLIDO (P. EJ. UN MAGNETAR)', sx - 260, sy - 70, 30, a)

M.counters = overlays

_orig = P4._seg_frame_orig
def seg_frame8(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'fecha': diag_fecha, 'papel': diag_papel}[d](t, tl)
        z = 1.0 + 0.05 * (1 - ease_out(tl / 0.25))
        return (M.cover(f, z) if z > 1.001 else f), o
    return _orig(t)
M.seg_frame = seg_frame8

if __name__ == '__main__':
    tag = 's8'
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
