# TTUD · Short 06 «Cleopatra vivió más cerca del iPhone que de las pirámides» — montaje (sistema rápido)
import sys, math, subprocess
import cv2, numpy as np
sys.path.insert(0, '/tmp/ttd/work')
import short02 as M
from short02 import W, H, FPS, smooth, ease_out, back_out, text_rgba, paste_rgba
import short04 as P4
from short05 import glow_shape, label, LIMA_BGR, ROJO_BGR

C = '/tmp/ttd/c06/'
M.DUR = 47.2
M.N = int(round(M.DUR * FPS))
ARENA = (120, 175, 215)  # BGR dorado arena

M.GR.update({
    'calido': dict(sat=0.95, tint=(1.06, 1.0, 0.9), gamma=0.95, gain=0.95),
    'ocaso':  dict(sat=1.0, tint=(1.05, 0.98, 0.9), gamma=0.92, gain=0.9),
    'piedra': dict(sat=0.75, tint=(1.04, 1.0, 0.92), gamma=0.9, gain=0.85),
    'faraon': dict(sat=0.9, tint=(1.05, 1.0, 0.92), lift=0.04, gamma=1.25, gain=1.15),
    'hoy':    dict(sat=1.0, tint=(1.0, 1.0, 1.0), gamma=1.0, gain=1.0),
})

M.SEG = [
    (0.00, 3.50, C + 'h223565.mp4', 3.0, 1.0, {'g': 'ocaso', 'z': (1.0, 1.10), 'cx': (0.72, 0.70)}),
    (3.50, 6.90, C + 'h77540.mp4', 1.0, 1.0, {'g': 'faraon', 'z': (1.0, 1.10), 'cx': (0.42, 0.45)}),
    (6.90, 12.35, C + 'h110991.mp4', 1.0, 0.9, {'g': 'calido', 'z': (1.15, 1.30), 'cx': (0.45, 0.50)}),
    (12.35, 17.85, C + 'h218681.mp4', 2.0, 1.0, {'g': 'piedra', 'z': (1.0, 1.12), 'cx': (0.55, 0.52)}),
    (17.85, 24.05, C + 'h170907.mp4', 1.0, 1.0, {'g': 'calido', 'z': (1.0, 1.08), 'cx': (0.30, 0.33)}),
    (24.05, 28.80, C + 'h204526.mp4', 1.0, 1.0, {'g': 'hoy', 'z': (1.0, 1.08), 'cx': (0.40, 0.42)}),
    (28.80, 34.65, None, 0, 0, {'diag': 'linea'}),
    (34.65, 36.05, C + 'h86267.mp4', 6.0, 1.0, {'g': 'calido', 'z': (1.0, 1.06), 'cx': (0.58, 0.58)}),
    (36.05, 42.95, None, 0, 0, {'diag': 'barras'}),
    (42.95, 47.20, None, 0, 0, {'endcard': True}),
]

M.TXT = [
    (0.05, 1.50, 'TE TIRO UNA DUDA…', 54, 640, 'mono', 'fade'),
    (1.55, 3.45, '¿QUIÉN VIVIÓ MÁS\nCERCA DE *QUIÉN*?', 110, 330, 'anton', 'pop'),
    (3.55, 6.85, '*CLEOPATRA*', 140, 330, 'anton', 'slam'),
    (4.25, 6.85, '¿DE LAS PIRÁMIDES…', 84, 470, 'anton', 'pop'),
    (5.50, 6.85, '…O DE *VOS*?', 120, 1540, 'anton', 'slam'),
    (6.95, 12.30, 'LA GRAN PIRÁMIDE\nSE TERMINÓ HACIA', 88, 330, 'anton', 'pop'),
    (12.40, 17.80, 'CLEOPATRA MURIÓ EN', 88, 330, 'anton', 'pop'),
    (17.90, 20.85, 'PARA ELLA, LAS PIRÁMIDES\nYA ERAN *ANTIQUÍSIMAS*', 88, 330, 'anton', 'pop'),
    (20.90, 24.00, 'COMO PARA NOSOTROS\nLA GRECIA DE *SÓCRATES*', 92, 330, 'anton', 'pop'),
    (24.10, 28.75, 'EL PRIMER *IPHONE*', 110, 330, 'anton', 'pop'),
    (28.85, 34.60, 'CLEOPATRA VIVIÓ MÁS CERCA\nDEL *IPHONE* QUE DE LAS *PIRÁMIDES*', 74, 300, 'anton', 'pop'),
    (34.70, 36.00, '¿CÓMO PUEDE *SER*?', 130, 330, 'anton', 'slam'),
    (36.10, 42.90, 'EL ANTIGUO EGIPTO\nDURÓ *CASI 3.000 AÑOS*', 94, 300, 'anton', 'pop'),
]
M.FLASH = [(3.54, 0.10, 255), (5.50, 0.08, 255), (28.82, 0.12, 255), (34.66, 0.10, 255)]

# --------------------------------------------------------------- diagramas
def fondo_arena(t):
    f = np.zeros((H, W, 3), np.uint8)
    y = np.linspace(0, 1, H)[:, None]
    top = np.array([40, 30, 22], np.float32); bot = np.array([25, 45, 70], np.float32)
    g = (top * (1 - y) + bot * y)
    f[:] = g[:, None, :].astype(np.uint8)
    # granos que flotan
    rng = np.random.default_rng(4)
    for i in range(140):
        x = (rng.uniform(0, W) + t * rng.uniform(8, 30)) % W; yy = (rng.uniform(0, H) - t * rng.uniform(5, 18)) % H
        cv2.circle(f, (int(x), int(yy)), 2, (90, 130, 160), -1, cv2.LINE_AA)
    return f

# años → posición en una línea vertical (de arriba = pasado a abajo = hoy)
Y0, Y1 = 560, 1650
def ypos(year):  # year negativo = a. C.
    return Y0 + (year - (-2600)) / (2030 - (-2600)) * (Y1 - Y0)

def marker(fr, y, txt, sub, col, a, side=1):
    x = W / 2
    cv2.circle(fr, (int(x), int(y)), 18, col, -1, cv2.LINE_AA)
    tx = x + side * 250
    paste_rgba(fr, text_rgba(txt, 78, 'anton'), tx, y - 20, 1.0, a)
    label(fr, sub, tx, y + 42, 34, a)

def diag_linea(t, tl):
    fr = fondo_arena(t)
    k = smooth(tl / 0.8)
    cv2.line(fr, (W // 2, Y0 - 40), (W // 2, int(Y0 - 40 + (Y1 + 80 - Y0) * k)), (200, 200, 200), 6, cv2.LINE_AA)
    yp, yc, yi = ypos(-2560), ypos(-30), ypos(2007)
    if tl > 0.4: marker(fr, yp, '2560 a. C.', 'GRAN PIRÁMIDE', ARENA, smooth((tl - 0.4) / 0.3), -1)
    if tl > 0.9: marker(fr, yc, '30 a. C.', 'CLEOPATRA', LIMA_BGR, smooth((tl - 0.9) / 0.3), 1)
    if tl > 1.4: marker(fr, yi, '2007', 'PRIMER IPHONE', (255, 200, 120), smooth((tl - 1.4) / 0.3), -1)
    # tramos con la cantidad de años
    if tl > 2.0:
        a = smooth((tl - 2.0) / 0.4)
        x = W / 2 + 70
        cv2.line(fr, (int(x), int(yp + 30)), (int(x), int(yc - 30)), ARENA, 10, cv2.LINE_AA)
        paste_rgba(fr, text_rgba('~2.530 AÑOS', 70, 'anton'), W / 2 + 280, (yp + yc) / 2 + 80, 1.0, a)
    if tl > 2.8:
        a = smooth((tl - 2.8) / 0.4)
        x = W / 2 - 70
        cv2.line(fr, (int(x), int(yc + 30)), (int(x), int(yi - 30)), LIMA_BGR, 10, cv2.LINE_AA)
        paste_rgba(fr, text_rgba('*~2.040 AÑOS*', 70, 'anton'), W / 2 - 280, (yc + yi) / 2 + 60, 1.0, a)
    return fr

def diag_barras(t, tl):
    fr = fondo_arena(t)
    # dos barras horizontales a escala: Egipto antiguo (~3.000) y Cleopatra→hoy (~2.056)
    L = 860; x0 = (W - L) / 2
    for i, (anos, txt, col, d0) in enumerate([(3000, 'ANTIGUO EGIPTO', ARENA, 0.3), (2055, 'DE CLEOPATRA A HOY', LIMA_BGR, 2.6)]):
        if tl < d0: continue
        k = ease_out((tl - d0) / 1.2); a = smooth((tl - d0) / 0.3)
        y = 900 + i * 380
        label(fr, txt, W / 2, y - 80, 44, a)
        cv2.rectangle(fr, (int(x0), int(y - 45)), (int(x0 + L), int(y + 45)), (60, 60, 60), 2, cv2.LINE_AA)
        cv2.rectangle(fr, (int(x0), int(y - 45)), (int(x0 + L * anos / 3000 * k), int(y + 45)), col, -1, cv2.LINE_AA)
        v = anos * k
        paste_rgba(fr, text_rgba('~' + f'{int(round(v / 10) * 10):,}'.replace(',', '.') + ' AÑOS', 80, 'anton'), W / 2, y + 120, 1.0, a)
    return fr

_orig = P4._seg_frame_orig
def seg_frame6(t):
    for (a, b, src, sin, sp, o) in M.SEG:
        if a <= t < b: break
    d = o.get('diag')
    if d:
        tl = t - a
        f = {'linea': diag_linea, 'barras': diag_barras}[d](t, tl)
        z = 1.0 + 0.05 * (1 - ease_out(tl / 0.25))
        if z > 1.001: f = M.cover(f, z)
        return f, o
    return _orig(t)
M.seg_frame = seg_frame6

def overlays(fr, t):
    if 8.9 <= t < 12.35:
        a = min(1, (t - 8.9) / 0.1) * min(1, (12.35 - t) / 0.15)
        v = 2560 * ease_out((t - 8.9) / 1.4)
        paste_rgba(fr, text_rgba(f'*{int(v)} a. C.*', 200, 'anton'), W / 2, 560, 1.0, a)
    if 13.4 <= t < 17.85:
        a = min(1, (t - 13.4) / 0.1) * min(1, (17.85 - t) / 0.15)
        paste_rgba(fr, text_rgba('*30 a. C.*', 220, 'anton'), W / 2, 520, 0.9 + 0.1 * back_out((t - 13.4) / 0.3), a)
        if t > 15.2:
            a2 = min(1, (t - 15.2) / 0.15) * min(1, (17.85 - t) / 0.15)
            paste_rgba(fr, text_rgba('~2.500 AÑOS\nDESPUÉS', 90, 'anton'), W / 2, 1520, 0.9 + 0.1 * back_out((t - 15.2) / 0.3), a2)
    if 25.3 <= t < 28.8:
        a = min(1, (t - 25.3) / 0.1) * min(1, (28.8 - t) / 0.15)
        paste_rgba(fr, text_rgba('*2007*', 240, 'anton'), W / 2, 520, 0.9 + 0.1 * back_out((t - 25.3) / 0.3), a)
        if t > 26.7:
            paste_rgba(fr, text_rgba('~2.000 AÑOS\nDESPUÉS DE CLEOPATRA', 76, 'anton'), W / 2, 1540, 1.0, min(1, (t - 26.7) / 0.15) * min(1, (28.8 - t) / 0.15))

M.counters = overlays

if __name__ == '__main__':
    tag = 's6'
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
