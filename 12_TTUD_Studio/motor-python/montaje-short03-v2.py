# TTUD · Short 03 «¿Y si quedaras en el espacio sin traje?» — montaje (reusa el motor del Short 02)
import sys, math, subprocess, numpy as np, cv2
sys.path.insert(0, '/tmp/ttd/work')
import importlib.util, os
spec = importlib.util.spec_from_file_location('short02', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'montaje-short02-v2.py')); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
smooth, ease_out, back_out, text_rgba, paste_rgba, W, H, FPS = M.smooth, M.ease_out, M.back_out, M.text_rgba, M.paste_rgba, M.W, M.H, M.FPS

E3 = '/tmp/ttd/esc3/'
CL3 = '/mnt/user-data/uploads/TE TIRO UNA DUDA/05_Recursos/Videos/short03/'
M.DUR = 60.0; M.N = int(M.DUR * FPS)

M.SEG = [
    (0.0, 5.80, E3 + 'A.mp4', 0.0, 1.0, {'z': (1.0, 1.2), 'cx': (0.5, 0.63), 'cy': (0.5, 0.40)}),
    (5.80, 11.95, E3 + 'B.mp4', 0.0, 1.0, {'z': (1.2, 1.24), 'cx': (0.66, 0.68), 'cy': (0.55, 0.55)}),
    (11.95, 17.85, CL3 + 'pava-hirviendo-105688.mp4', 40.0, 1.0, {'g': 'hervor', 'z': (2.2, 2.5), 'cy': (0.52, 0.50)}),
    (17.85, 22.40, E3 + 'D.mp4', 0.0, 1.0, {'z': (1.1, 1.2), 'cx': (0.6, 0.64)}),
    (22.40, 25.55, CL3 + 'buceador-47414.mp4', 1.5, 1.0, {'g': 'buceo', 'z': (1.0, 1.10)}),
    (25.55, 31.95, E3 + 'F.mp4', 0.0, 1.0, {'tunel': True}),
    (31.95, 38.40, E3 + 'G.mp4', 0.0, 1.0, {}),
    (38.40, 44.80, E3 + 'H.mp4', 0.0, 1.0, {'g': 'archivo', 'film': True}),
    (44.80, 48.60, CL3 + 'pava-hirviendo-105688.mp4', 46.0, 0.6, {'g': 'archivo', 'film': True, 'z': (2.8, 3.1), 'cy': (0.58, 0.56)}),
    (48.60, 56.10, E3 + 'I.mp4', 0.0, 1.0, {}),
    (56.10, 60.0, None, 0, 0, {'endcard': True}),
]
M.GR.update({
    'hervor': dict(sat=0.6, tint=(0.8, 0.92, 1.1), gamma=0.85, gain=0.8),
    'buceo': dict(sat=0.7, tint=(0.75, 0.95, 1.05), gamma=0.85, gain=0.8),
    'archivo': dict(sat=0.0, tint=(1.05, 1.0, 0.92), lift=0.02, gamma=0.9, gain=0.92),
})

M.TXT = [
    (0.05, 1.45, 'TE TIRO UNA DUDA…', 54, 420, 'mono', 'fade'),
    (1.55, 5.75, '¿Y SI QUEDARAS', 110, 330, 'anton', 'pop'),
    (2.60, 5.75, 'FLOTANDO EN EL ESPACIO', 84, 450, 'anton', 'pop'),
    (3.90, 5.75, '*SIN TRAJE?*', 200, 1400, 'anton', 'slam'),
    (5.90, 7.60, 'LO QUE NO PASA:', 96, 330, 'anton', 'pop'),
    (7.62, 11.90, '*NO EXPLOTÁS*', 170, 330, 'anton', 'slam'),
    (9.10, 11.90, 'LA PIEL ES ELÁSTICA\nY AGUANTA', 78, 1430, 'anton', 'pop'),
    (12.00, 17.80, 'SIN *PRESIÓN*', 130, 330, 'anton', 'slam'),
    (13.30, 17.80, 'EL AGUA DEL CUERPO\n*HIERVE*', 96, 520, 'anton', 'pop'),
    (15.96, 17.80, 'AUNQUE ESTÉ TIBIA', 52, 1420, 'mono', 'fade'),
    (17.90, 22.35, 'TE *HINCHÁS*', 150, 330, 'anton', 'slam'),
    (20.10, 22.35, 'EL AIRE SE ESCAPA\nDE LOS PULMONES', 78, 1430, 'anton', 'pop'),
    (22.45, 25.50, '*NO* AGUANTES\nLA RESPIRACIÓN', 120, 360, 'anton', 'slam'),
    (23.95, 25.50, 'PODRÍAN DAÑARSE TUS PULMONES', 40, 1430, 'mono', 'fade'),
    (25.60, 29.60, 'LO MÁS RÁPIDO:', 96, 330, 'anton', 'pop'),
    (27.00, 29.60, 'EN 10 A 15 SEGUNDOS', 52, 1400, 'mono', 'fade'),
    (29.70, 31.90, 'TE *DESMAYÁS*', 150, 900, 'anton', 'slam'),
    (31.30, 33.90, '¿Y EL *FRÍO*?', 140, 330, 'anton', 'slam'),
    (33.90, 38.35, 'TARDA MÁS\nDE LO QUE CREÉS', 104, 330, 'anton', 'pop'),
    (35.40, 38.35, 'EN EL VACÍO CASI NO PERDÉS CALOR', 38, 1430, 'mono', 'fade'),
    (38.45, 44.75, '*1966*', 220, 360, 'anton', 'slam'),
    (40.60, 44.75, 'NASA · PRUEBA EN CÁMARA DE VACÍO', 40, 1480, 'mono', 'fade'),
    (44.85, 48.55, 'LA SALIVA LE\n*BURBUJEABA*', 120, 360, 'anton', 'pop'),
    (48.70, 51.40, '*SOBREVIVIÓ*', 170, 330, 'anton', 'slam'),
    (51.50, 54.15, 'SIN AYUDA:\nMENOS DE *2 MINUTOS*', 104, 330, 'anton', 'pop'),
    (54.20, 56.05, 'EL TRAJE NO ES\nPARA LA *FOTO*', 112, 330, 'anton', 'slam'),
]

def counters3(fr, t):
    # cuenta 15 -> 0 (desmayo)
    if 26.6 <= t < 29.65:
        v = 15 * (1 - (t - 26.6) / 2.9)
        txt = f'{max(0, math.ceil(v)):d}'
        k = (t * FPS) % 30 / 30
        paste_rgba(fr, text_rgba('*' + txt + '*' if v < 5 else txt, 330, 'anton'), W / 2, 900, 1.0 + 0.1 * (1 - ease_out(min(1, ((t - 26.6) % 0.24) / 0.2))), min(1, (t - 26.6) / 0.1) * min(1, (29.65 - t) / 0.15))
        paste_rgba(fr, text_rgba('SEGUNDOS', 40, 'mono', 4), W / 2, 1150, 1.0, min(1, (t - 26.6) / 0.1) * min(1, (29.65 - t) / 0.15))
    # termómetro lento
    if 34.0 <= t < 38.35:
        temp = 36.5 - 1.5 * smooth((t - 34.0) / 4.3)
        s = f'{temp:.1f} °C'.replace('.', ',')
        paste_rgba(fr, text_rgba(s, 200, 'anton'), W / 2, 1180, 1.0, min(1, (t - 34.0) / 0.15) * min(1, (38.35 - t) / 0.2))
M.counters = counters3
M.FLASH = [(7.62, 0.12, 255), (48.60, 0.15, 255)]

_orig_seg = M.seg_frame
_film = None
def seg_frame3(t):
    global _film
    img, o = _orig_seg(t)
    if o.get('tunel'):
        # visión de túnel: se cierra hacia el negro con el conteo
        k = smooth((t - 27.5) / 3.6)
        if k > 0:
            y, x = np.ogrid[:H, :W]
            d = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2)
            r = 1.5 - 1.45 * k
            m = np.clip((r - d) / 0.35, 0, 1).astype(np.float32)
            img = (img.astype(np.float32) * m[..., None]).astype(np.uint8)
    if o.get('film'):
        if _film is None: _film = M.Reader(CL3 + 'pelicula-grano-17089.mp4')
        f = _film.at((t * 1.0) % 9.5)
        if f is not None:
            f = cv2.resize(f, (H, H))[:, (H - W) // 2:(H - W) // 2 + W]
            img = cv2.multiply(img, f, scale=1 / 255.0)
        # parpadeo de proyector
        img = cv2.convertScaleAbs(img, alpha=1.0 + 0.06 * math.sin(t * 47) + 0.04 * math.sin(t * 13))
    return img, o
M.seg_frame = seg_frame3

if __name__ == '__main__':
    if sys.argv[1] == 'still':
        for ts in sys.argv[2:]:
            t = float(ts); n = int(round(t * FPS))
            cv2.imwrite(f'/tmp/ttd/s3_{t:05.2f}.jpg', M.render(n), [cv2.IMWRITE_JPEG_QUALITY, 88])
    else:
        out = sys.argv[2]
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                              '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '17', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
        for n in range(M.N):
            p.stdin.write(M.render(n).tobytes())
            if n % 300 == 0: print('frame', n, flush=True)
        p.stdin.close(); p.wait(); print('done', p.returncode)
