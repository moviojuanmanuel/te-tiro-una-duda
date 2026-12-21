# TRASPASO · TE TIRO UNA DUDA · Short 01 «¿Y si la Tierra frena un segundo?»
_Escrito el 17/12/2026 ~00:15 (Buenos Aires) para que otro Claude retome sin preguntar._

## Quién / qué
- Juan Manuel Movio (diseñador multimedial, Buenos Aires). Hablarle en castellano rioplatense.
- Canal de curiosidades TE TIRO UNA DUDA (YouTube / TikTok / IG). Marca elegida: **B «Globo»**: azul #2340FF, lima #C6F432, blanco, azul noche #0A0F3D. Tipos: Unbounded 800, Inter, JetBrains Mono. **Para los videos: Anton** (elegida el 16/12).
- Reglas del brief: no inventar datos; no comprar ni publicar sin OK; todo video pasa por aprobación humana; no asumir API gratis.
- Reglas de Juan: nunca pisar archivos (guardar -v2, -v3…); actualizar ESTADO y BITACORA al terminar algo; no correr Windows Update; en 3D no reemplazar materiales suyos; **nunca nombrar ubicaciones puntuales (va para todo el mundo)**; cuidar los créditos de ElevenLabs (una toma por video).

## Estado del Short 01 (lo que ya está)
1. **Guion v4 APROBADO**: `03_Guiones/guion-short-01-tierra-frena-v4.md` (con fuentes).
2. **Voz generada** en ElevenLabs Starter (cuenta de Juan, ~38.700 créditos restantes): voz **Lionel - Natural and Versatile Narrator**, modelo Eleven v4, toma de **1:12 (72,9 s)**. Está en el Historial de ElevenLabs. **FALTA bajarla**: el navegador integrado no guarda descargas → Juan tiene que descargarla a `D:\Downloads`. Después copiarla a `05_Recursos/Voz/short01/voz-short01-lionel-v1.mp3`.
   - Ojo: en ElevenLabs pegar el texto en UN solo párrafo (con saltos de línea solo genera el primero).
   - Tiempos de cada frase medidos sobre la toma (están en `SEG` dentro de `short01.py`).
3. **Personaje APROBADO (rig v7)**: `04_Personajes/` (hoja, base SVG por capas, `personaje-v7.py`, `LEEME-rig-v7.md`, prueba de articulaciones). Buzo lima con el globo, jean, zapas blancas, pelo azul noche simple con flequillito y mechones, cejas cerca de los ojos. Sin nombre todavía.
   - Pendiente que pidió Juan: personas secundarias con la MISMA estética; revisar la sombra de la pose «sale volando» (ya se separó la sombra del personaje en el motor: `draw_pj(..., sombra, altura)`).
4. **Video v1 (motor propio en Python)**: carpeta `07_After_Effects/motor-python/` (o `12_TTUD_Studio/motor-python/`): `motor.py`, `short01.py`, `tierra.py`, `personaje.py`.
   - Render: `python3 short01.py render salida.mp4 0 2238` (o en 2 mitades en paralelo y concat). Cuadros sueltos: `python3 short01.py stills hoja.png 1.0,5.0,...`.
   - Tierra 3D real en numpy (esfera texturizada con la máscara de Natural Earth `06_Blender/short01/texturas/tierra-mascara-continentes-4k.png`), con giro, frenazo con squash, ecuador lima, día/noche, morph al supercontinente.
   - 10 escenas: gancho → la Tierra gira (contador 1.700 km/h, ecuador) → vos arriba de la Tierra → FRENA (destello + sacudón) → salís volando, pasás al avión → ciudad que sale volando → viento 1.600 vs Patricia 345 → océanos y terremotos → ¿sobreviviría alguien? (polo + tormenta) → Tierra quieta (1 día = 1 año, supercontinente) → tranqui (1,7 ms por siglo) → cierre con logo y «tirame una duda».
   - Subtítulos con la palabra activa en pastilla lima; barra de progreso lima arriba.
5. **Cambio de estética pedido por Juan (17/12 00:10)**: «menos infantil, un poco más oscuro, más suspenso, pero divertido». Ya aplicado en el motor: fondo noche (#070A26) con foco de luz azul, estrellas/polvo que titilan, viñeta fuerte, grano de película, halo atmosférico azul en la Tierra, océanos azul profundo con sombra noche, textos lima con brillo, ciudad nocturna con ventanas lima. **Falta**: cambiar la música (la «Retro Quirky Fun» es demasiado infantil) por una de suspenso/curiosidad de Pixabay (buscar "suspense", "mysterious curious"; bajar con curl desde After Effects: `system.callSystem('curl ...')` a la URL oficial `cdn.pixabay.com/download/audio/...`) y anotar créditos en `05_Recursos/creditos-sonido-short01.md`.
6. Referencia de estilo que mandó Juan: TikTok de @psicologo_nicolassalcedo (protagonista que actúa cada frase, escenas con luz suave, cámara que empuja lento, subtítulos con palabra activa). Para TTUD: eso con la paleta de marca, más pulso en los golpes y ahora más oscuro.

## Último estado (00:25)
- Render v1 con la estética oscura hecho: vista previa SIN audio en `08_Shorts/short01-preview-oscuro-sin-audio-v1.mp4` (720p). El render 1080p salió de 370 MB por el grano: bajar el grano (alpha 16 → 8 en `motor.grano`) antes del final.
- Música elegida (suspenso + curiosa, Pixabay, licencia Pixabay): **«Mysterious Fog Curious Discovery» de alex-morgan** (1:29). URL de descarga: `https://cdn.pixabay.com/download/audio/2026/07/28/audio_dca3f157b3.mp3?filename=alex-morgan-mysterious-fog-curious-discovery-575877.mp3`. Página: https://pixabay.com/music/electronic-mysterious-fog-curious-discovery-575877/ . Guardar como `05_Recursos/Musica/short01/musica-mysterious-fog-curious-discovery.mp3` y sumarla a los créditos.
- After Effects quedó colgado (el bridge no responde: probablemente un diálogo abierto o un callSystem trabado). Revisar con captura de pantalla antes de usarlo; si hace falta, cerrar el diálogo.
- El espacio de trabajo de Claude no puede bajar de cdn.pixabay.com (proxy 403): bajar desde la PC (After Effects curl) y después stage.

## Pedidos nuevos de Juan (00:26) — Juan dio su OK para seguir mientras duerme
- **Sin subtítulos** (ya sacados en `short01.py`).
- **Más movimiento todo el tiempo**: más zoom de cámara al texto, que nunca haya planos estáticos, más animación. Ya agregado en el código: `cam_extra()` hace zoom + paneo hacia cada texto grande que entra (lee los `texto(...)` del propio archivo) y una deriva constante tipo cámara en mano; los textos flotan levemente después del pop. Falta revisarlo en cuadros, sumar más animación donde quede quieto (ej. Tierra quieta, cierre) y re-renderizar.
- Grano bajado a alpha 8.

## Cómo seguir (en orden)
1. Si la voz está en `D:\Downloads` (buscar mp3 reciente de ElevenLabs), copiarla a `05_Recursos/Voz/short01/` y usarla.
2. Bajar música de suspenso (Pixabay) + armar mezcla: voz 0 dB, música −20 dB con ducking, SFX en los golpes (16,0 frenazo `impacto-boom`, 16,64 `whoosh-cinematic`, 21–22,5 `pop`/`burbuja-pop`, 23,46 `viento-fuerte`, 37,6 `ola`, 39,6 `temblor-grietas`, 47,3 `viento-fuerte`, 64,96 `reloj-tic-tac`, 71,4 `notificacion`). SFX en `05_Recursos/SFX/short01/`.
3. Renderizar el video final (1080×1920, 30 fps, ~74,6 s) y entregarlo a Juan **para aprobación** en `08_Shorts/short01-tierra-frena-v2.mp4`. NO publicar.
4. Actualizar ESTADO y BITACORA (versiones nuevas) en `D:\Desktop\TE TIRO UNA DUDA\` y en `D:\Desktop\Claude\te tiro una duda\00_instrucciones\`.

## Herramientas que funcionan
- After Effects MCP (puerto 7777) para correr ExtendScript; `system.callSystem` sirve para curl. Ojo: un `callSystem` que espera a un proceso cuelga el bridge.
- Blender MCP (5.2, puerto 9876): archivo `06_Blender/short01/ttud-short01-tierra-3d-v2.blend`.
- El navegador integrado no guarda descargas y la página de ElevenLabs no puede mandar datos a localhost (CSP/red privada).
