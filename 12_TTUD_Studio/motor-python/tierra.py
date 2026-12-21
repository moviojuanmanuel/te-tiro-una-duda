"""Tierra toon de marca en numpy (proyección 3D real de una esfera texturizada)."""
import numpy as np
from PIL import Image

def _hex(h): h = h.lstrip('#'); return np.array([int(h[i:i+2], 16) for i in (0, 2, 4)], np.float32)
OCEANO, OCEANO_S = _hex('#2340FF'), _hex('#111A66')
TIERRA, TIERRA_S = _hex('#C6F432'), _hex('#4E6E0E')
NOCHE_O, NOCHE_T = _hex('#0B1150'), _hex('#2F4A08')
CONTORNO = _hex('#0A0F3D')

_mask = None
def mascara():
    global _mask
    if _mask is None:
        im = Image.open('/mnt/user-data/outputs/ttud/short01/3d/tierra-mascara-continentes-4k.png').convert('L').resize((2048, 1024), Image.LANCZOS)
        _mask = np.asarray(im, np.float32) / 255.0
    return _mask

_cache = {}
def _grid(S):
    if S not in _cache:
        y, x = np.mgrid[0:S, 0:S].astype(np.float32)
        nx = (x + 0.5 - S/2) / (S/2 * 0.94); ny = -(y + 0.5 - S/2) / (S/2 * 0.94)
        r2 = nx*nx + ny*ny
        nz = np.sqrt(np.clip(1 - r2, 0, 1))
        _cache[S] = (nx, ny, nz, r2)
    return _cache[S]

def rot_x(a):
    c, s = np.cos(a), np.sin(a); return np.array([[1, 0, 0], [0, c, -s], [0, s, c]], np.float32)
def rot_z(a):
    c, s = np.cos(a), np.sin(a); return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]], np.float32)

def render(S=900, giro=0.0, inclinacion=23.4, vista_lat=-8.0, luz=(-0.45, 0.55, 0.7),
           dia_noche=False, sol=None, morph=0.0, borde=0.035, ecuador=0.0):
    """giro: grados de rotación hacia el este. vista_lat: latitud que mira la cámara.
    dia_noche: sombra dura de noche (terminador). morph 0..1: océanos a los polos / supercontinente."""
    nx, ny, nz, r2 = _grid(S)
    inside = r2 <= 1.0
    # vector de superficie en coords de cámara: x derecha, y arriba, z hacia cámara
    # pasar a coords del planeta: deshacer vista_lat (rot x), inclinación (rot z sobre eje de visión) y giro
    P = np.stack([nx, ny, nz], -1)
    M = rot_z(np.radians(-inclinacion)) @ rot_x(np.radians(vista_lat))
    # coords planeta con eje Z = polo norte: cámara mira desde -Y del planeta
    v = P @ M  # (aplicar inversa = traspuesta)
    X, Y, Z = v[..., 0], v[..., 2], v[..., 1]  # mapear: cam z -> planeta -Y (frente)
    Y = -Y
    lat = np.degrees(np.arcsin(np.clip(Z, -1, 1)))
    lon = np.degrees(np.arctan2(X, -Y)) - giro
    m = mascara()
    u = ((lon + 180) % 360) / 360 * (m.shape[1] - 1)
    vv = (90 - lat) / 180 * (m.shape[0] - 1)
    land = m[vv.astype(np.int32).clip(0, m.shape[0]-1), u.astype(np.int32).clip(0, m.shape[1]-1)]
    if morph > 0:
        # supercontinente ecuatorial con borde irregular y océanos en los polos
        ruido = 6 * np.sin(np.radians(lon) * 3 + 1) + 4 * np.sin(np.radians(lon) * 7 + 2)
        nueva = (np.abs(lat) < 27 + ruido).astype(np.float32)
        land = land * (1 - morph) + nueva * morph
    land = (land > 0.5).astype(np.float32)[..., None]
    # luz toon
    L = np.array(luz, np.float32); L /= np.linalg.norm(L)
    d = nx*L[0] + ny*L[1] + nz*L[2]
    lit = (d > 0.12).astype(np.float32)[..., None]
    col = (land*TIERRA + (1-land)*OCEANO) * lit + (land*TIERRA_S + (1-land)*OCEANO_S) * (1-lit)
    if dia_noche:
        Sv = np.array(sol if sol else (1, 0, 0.15), np.float32); Sv /= np.linalg.norm(Sv)
        dn = (nx*Sv[0] + ny*Sv[1] + nz*Sv[2] > 0).astype(np.float32)[..., None]
        col = col * dn + (land*NOCHE_T + (1-land)*NOCHE_O) * (1-dn)
    if ecuador > 0:
        band = (np.abs(lat) < 1.6)[..., None].astype(np.float32) * ecuador
        col = col*(1-band) + np.array([198, 244, 50], np.float32)*band
        band2 = (np.abs(np.abs(lat) - 2.6) < 0.7)[..., None].astype(np.float32) * ecuador
        col = col*(1-band2) + CONTORNO*band2
    # contorno
    edge = (r2 > (1 - borde*2)) & inside
    col[edge] = CONTORNO
    a = inside.astype(np.float32)
    # antialias del borde exterior
    rr = np.sqrt(r2)
    a = np.clip((1.0 - rr) * S * 0.47, 0, 1) * (rr <= 1.0 + 2/S)
    out = np.zeros((S, S, 4), np.uint8)
    out[..., :3] = np.clip(col, 0, 255).astype(np.uint8)
    out[..., 3] = (a * 255).astype(np.uint8)
    return out

if __name__ == '__main__':
    import sys
    ims = [render(500, g) for g in (0, 60, 120)] + [render(500, 40, dia_noche=True), render(500, 40, morph=1.0)]
    Image.fromarray(np.concatenate(ims, 1)).save(sys.argv[1])
