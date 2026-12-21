# TRASPASO TTUD v7 — 18/12/2026, madrugada (reemplaza al v6; el v4 sigue valiendo para lo anterior)

Juan Manuel se fue a dormir y pidió: terminar el Short 02 dedicándole toda la noche, con la estética «realista pero mezclando motion»; después seguir con las próximas ideas; ElevenLabs al final y cuidando créditos (la meta es ~10 Shorts por día + largos).

## Short 02 «¿Y si el Sol se apagara de golpe?» — VIDEO COMPLETO v1
- **Video:** `08_Shorts/short02-sol-se-apaga-v1.mp4` (1080×1920, 30 fps, 74,5 s, −14 LUFS). NO publicar sin el OK de Juan.
- **Cómo está hecho:** escenas 3D en Blender (Cycles, mismo look de la escena 1 aprobada) + clips reales de Pixabay gradeados + tipografía animada (Anton blanco con la palabra clave en lima #C6F432, como el Short 01) + contadores (8:20, 30 km/s, °C, 5.000 millones) + escarcha, viñeta y grano. El montaje lo hace un script de Python (no After Effects).

### Escenas 3D — `06_Blender/short02/short02-espacio-v4.blend` (copia nueva; v1–v3 intactos)
| Escena Blender | Tiempo en el video | Qué muestra | Render |
|---|---|---|---|
| esc01 (la aprobada) | 0–5 s | El Sol se apaga | `render/esc01-sol-se-apaga-v4-cycles.mp4` |
| s02 | 5–12,6 s | Sol apagado; el último frente de luz (anillo) viaja hacia la Tierra, que sigue iluminada | `render/esc02-luz-en-camino-v1.mp4` |
| s03 | 12,6–19,75 s | Vista de la órbita: la Tierra sigue girando alrededor de un hueco; el anillo de luz se acerca | `render/esc03-orbita-v1.mp4` |
| s04 | 19,75–24,2 s | Primer plano de la Tierra: se corta la luz en «noche» (cuadro 60) y quedan las luces de las ciudades | `render/esc04-noche-v1.mp4` |
| s05 | 24,2–28,7 s | La Luna se apaga (cuadro 61) | `render/esc05-luna-v1.mp4` |
| s06 | 28,7–33,6 s | La Tierra sale por la tangente: la órbita sigue curva y la estela va recta | `render/esc06-tangente-v1.mp4` |
| s07 | 33,6–41,45 s | La Tierra se congela (material `tierra_hielo`, propiedad de escena `hielo` 0→0,8) | `render/esc07-hielo-v1.mp4` |
- Sistema de luces: cada escena tiene sus propiedades `sol_on` (brillo del disco del Sol), `luz_on` (luz sobre la Tierra; alimenta el driver de la lámpara) y `tosun` (vector hacia el Sol, para el lado noche). Hay que retargetear el driver de la lámpara cuando se copia una escena.
- Luna: el material `luna_real` original tiene la proyección esférica descentrada (estiramientos). En s05 se usa `luna_s05` con un nodo Mapping (escala 1/0,54, ubicación 0,5). La Tierra no se tocó (está aprobada así).
- Render en segundo plano: `blender -b archivo --python render/_gpu.py -S s02 -a -S s03 -a …` (OptiX, 64 muestras, ~3,7 s por cuadro). Encode a mp4 con `render/_encode.py` (Blender sin interfaz, secuenciador, H.264 casi sin pérdida): `blender -b --factory-startup --python _encode.py -- CARPETA N_CUADROS SALIDA.mp4`.
- **Ojo:** la carpeta `render/esc02-v1/` mezcla cuadros: f_0001–f_0228 son los nuevos; f_0229–f_0386 son de una prueba anterior de la escena 2 (otro Claude, que ya estaba en `esc02-rayo-luz-v1-cycles.mp4`). Al renderizar se pisaron sin querer f_0151–f_0228 de esa prueba; su video quedó intacto.

### Montaje y sonido — `12_TTUD_Studio/motor-python/`
- `montaje-short02-v1.py`: arma el video (segmentos, gradeo por clip, textos, contadores, escarcha, cierre con logo). `python3 montaje-short02-v1.py full salida.mp4` o `still 12.5 30.2` para cuadros sueltos. Lee las escenas desde `/tmp/ttd/esc/escNN.mp4` y los clips desde la carpeta de recursos: ajustar rutas arriba del archivo.
- `mezcla-short02-v1.py`: voz arriba de todo; música «Space Ambient» con ducking, que se corta en seco en «noche» y vuelve; 33 SFX grabados; loudnorm −14 LUFS.
- Créditos completos: `05_Recursos/creditos-short02-v2.md` (las texturas CC BY 4.0 hay que nombrarlas en la descripción).

## Short 03 «¿Y si quedaras en el espacio sin traje?» — EN PRODUCCIÓN
- Guion: `03_Guiones/guion-short-03-espacio-sin-traje-v1.md` (con fuentes: ESA, NASA, Live Science, Scientific American, Space.com).
- **Voz generada** (Juan dio el OK de usar ElevenLabs): una sola generación, ~926 créditos, quedan ~36.700. Toma 1 elegida (57,6 s) y toma 2 de reserva en `05_Recursos/Voz/short03/`. Tiempos aproximados: `03_Guiones/tiempos-voz-short03-v1.md`.
- **Cómo se bajó el audio de ElevenLabs sin que Juan intervenga:** el navegador integrado no guarda descargas, así que se levantó un receptor HTTP en `127.0.0.1:8765` dentro de Blender y en la página de ElevenLabs se interceptó el clic de «Descargar» para mandar ese mismo archivo al receptor. Queda en `05_Recursos/Voz/_recibido/` (ojo: si dos descargas tienen el mismo nombre, la segunda pisa a la primera; renombrar entre una y otra).
- 3D: `06_Blender/short03/short03-sin-traje-v1.blend`: el maniquí 3D (de `short01/v5/personaje-3d-v1.blend`) flotando sobre la Tierra realista del Short 02. Escenas A, B, D, F, G, H, I (ver el guion plano a plano). Render en `06_Blender/short03/render/`.
- Montaje: `montaje-short03-v1.py` (reusa el motor del Short 02) y `mezcla-short03-v1.py`.
- Clips: `05_Recursos/Videos/short03/` (pava hirviendo, buceador, grano de película). SFX: `05_Recursos/SFX/short03/`.
