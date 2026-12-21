# TRASPASO TTUD v5 — 17/12 (complementa TRASPASO-ttud-v4.md)

## Short 02 «¿Y si el Sol se apagara de golpe?» — avance
- Escena 1 (0–5 s) hecha en 3D: `06_Blender/short02/short02-espacio-v1.blend`
  - Cámara fija en el origen mirando +Y (rot 90°,0,0; lente 28) con un push lento (y 0→1.8, tilt 90→92°, frames 1–150).
  - Luz: ahora es SUN (`luz_sol`, 4 W/m², dirección (0.75,0.45,-0.5)) — la point light no iluminaba bien la Tierra.
  - Bloom: Glare tipo Bloom, Quality High, Strength 0.5, Size 0.6 (antes salía cruz/estrella).
  - Apagado «de golpe»: emisión del Sol, energía de la luz y emisión de la atmósfera con keyframes. Parpadeo en los frames 110–115 y apagado total en el 117 (≈3.9 s, coincide con «de golpe» a 3.66 s).
  - La Tierra rota 25° en la escena.
- Render: `06_Blender/short02/render/esc01-sol-se-apaga-v2.mp4` (v1 dejaba la atmósfera brillando después del apagado).
- Preview con voz: `08_Shorts/short02-esc01-preview-v1.mp4` (mandado al usuario para su OK).

## Próximo
1. Escena 2 (5–12 s): rayo de luz viajando hacia la Tierra + cronómetro 8:20 (texto Anton solo si suma; nada de subtítulos).
2. Escena 3 (12–20 s): órbita alrededor del hueco oscuro (la gravedad sigue).
3. Seguir el guion con `03_Guiones/tiempos-voz-short02-v2.md`. Música: Pixabay, bajada con urllib desde Blender.
4. Maniquí 3D (`06_Blender/short01/v5/personaje-3d-v1.blend`): pulir la pelvis, las manos y el pecho antes de usarlo (escenas de frío, bosque y cueva).
