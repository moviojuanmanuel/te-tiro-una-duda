# TRASPASO · TE TIRO UNA DUDA (17/12/2026 ~10:55) — para un Claude nuevo
Leer primero: `D:\Desktop\Claude\te tiro una duda\00_instrucciones\ESTADO-v12.md` y `BITACORA-v10.md`.

## Rumbo actual (decisión de Juan, 17/12)
- La estética de marca (azul #2340FF / lima #C6F432 / Anton) queda SOLO para el logo y el cierre. Los videos son libres: lo mejor posible, inspirados en el TikTok de referencia (protagonista que actúa cada frase, escenas cinematográficas, cámara viva, transiciones suaves), con MUCHO 3D (Blender 5.2 vía MCP) para que no parezca un video típico.
- Nada infantil: el protagonista es un **maniquí 3D adulto, sin cara** (`06_Blender/short01/v5/personaje-3d-v1.blend`, rig `RIG` con 20 huesos; ver `plan-short01-v5-3d-v2.md`). Personas secundarias: misma estética.
- Sin subtítulos. Textos clave grandes y pocos. Cámara: empujes lentos, nada de zoom con rebote; que nunca quede quieto.
- Sonido: la voz manda siempre; música y efectos detrás con ducking (ver `12_TTUD_Studio/motor-python/mezcla-v2.py`).
- Nunca nombrar ubicaciones puntuales (el canal es para todo el mundo). Nunca publicar sin el OK de Juan. Una sola toma de voz por video (ElevenLabs Starter, ~37.600 créditos).

## Short 01 «¿Y si la Tierra frena un segundo?»
- Versión entregada vigente: `08_Shorts/short01-tierra-frena-v4.mp4` (2D/2.5D con ciudad 3D, silueta). Juan pidió rehacerlo en 3D completo (plan: `03_Guiones/plan-short01-v5-3d-v2.md`). Voz: `05_Recursos/Voz/short01/voz-short01-lionel-v1.mp3` (72,9 s, tiempos en `SEG` de `short01-v4.py`).

## Short 02 «¿Y si el Sol se apagara de golpe?» (NUEVO)
- Guion v1 APROBADO: `03_Guiones/guion-short-02-sol-se-apaga-v1.md` (con fuentes).
- Voz lista: `05_Recursos/Voz/short02/voz-short02-lionel-v1.mp3` (74,03 s). Tiempos por frase: `03_Guiones/tiempos-voz-short02-v2.md`.
- Falta: producción 3D (escenas en el guion: Sol que se apaga, haz de luz + cronómetro 8:20, órbita alrededor de un hueco, noche y Luna que se apaga, Tierra que sale disparada, escarcha y termómetro, bosque, corte del océano, cueva con luces de cultivo, amanecer, logo). Música: buscar en Pixabay algo de suspenso/espacio (bajar desde Blender con urllib: el espacio de Claude no llega a cdn.pixabay.com; el navegador tampoco puede mandar archivos a la PC).

## Trucos técnicos que funcionan
- Blender MCP: tras `read_homefile` usar `bpy.context.temp_override(window=bpy.context.window_manager.windows[0], ...)` para operadores. Render a `.mov` QuickTime PNG con alfa y después `device_stage_files` (un solo archivo).
- Descargas de internet a la PC: Blender `urllib.request` (con User-Agent). After Effects quedó colgado; revisarlo con captura antes de usarlo.
- Motor Python de composición: `12_TTUD_Studio/motor-python/` (motor-v5.py, short01-v4.py, tierra-v2.py, mezcla-v2.py).
