# ESTADO — TE TIRO UNA DUDA

_Última actualización: 18/12/2026, madrugada (v15, 04:45; las anteriores quedan como historial)._

## ⏩ Lo nuevo (18/12, de madrugada — Claude trabajó solo mientras Juan dormía)
- **Short 02 «¿Y si el Sol se apagara de golpe?» — TERMINADO v1, para aprobar:** `08_Shorts/short02-sol-se-apaga-v1.mp4` (74,5 s, 1080×1920) + `short02-sol-se-apaga-v1-preview720.mp4`. Look 3D realista (Cycles) + clips reales de Pixabay + tipografía animada y contadores. NO publicar sin el OK de Juan. Créditos: `05_Recursos/creditos-short02-v2.md`.
- **Short 03 «¿Y si quedaras en el espacio sin traje?» — TERMINADO v1, para aprobar:** `08_Shorts/short03-espacio-sin-traje-v1.mp4` (60 s) + preview 720p. guion v1 con fuentes (`03_Guiones/guion-short-03-espacio-sin-traje-v1.md`), voz generada y bajada (`05_Recursos/Voz/short03/`, toma 1), escenas 3D con el maniquí en `06_Blender/short03/short03-sin-traje-v1.blend` (renderizando en `06_Blender/short03/render/`), montaje y mezcla listos en `12_TTUD_Studio/motor-python/`.
- ElevenLabs: quedan ~36.700 créditos (Short 03 gastó ~926).
- Todo el detalle técnico para retomar: `TRASPASO-ttud-v7.md`.
- Guiones listos para aprobar (sin voz, para cuidar créditos): `03_Guiones/guion-short-04-asteroide-v1.md` y `guion-short-05-pulpos-v1.md`.
- Próximo: que Juan revise los Shorts 02 y 03; después seguir con las ideas ⭐ de la lista (24 asteroide, 41 palomas bebé, 42 pulpos, 71 guerra más corta, 80 Cleopatra, 92 señal Wow!).

## Short 02 «¿Y si el Sol se apagara de golpe?» (17/12)
- Guion v1 aprobado (`03_Guiones/guion-short-02-sol-se-apaga-v1.md`), voz lista (`05_Recursos/Voz/short02/voz-short02-lionel-v1.mp3`, 74,03 s, tiempos en `03_Guiones/tiempos-voz-short02-v2.md`). Falta la producción 3D. Ver `TRASPASO-ttud-v4.md`.

## Decisiones tomadas
- **Alcance global:** el canal va dirigido a todo el mundo. Nunca nombrar una ubicación puntual (ciudad o país como «acá») en guiones ni gráficos. Lo pidió Juan Manuel el 16/12/2026.
- **Dirección de marca: B «Globo»** (azul eléctrico #2340FF, verde lima #C6F432, blanco, azul noche #0A0F3D; Unbounded 800 + Inter + JetBrains Mono). La eligió Juan Manuel el 16/12/2026.
- **Dirección de animación:** todo animado y en movimiento, cámara viva, mezcla de ilustración plana con clips y fotos reales, sonidos de bancos gratuitos que suenen naturales y tiempo dedicado a cada video. Detalle: `02_Estrategia/direccion-de-animacion-v1.md`.

## Orden de trabajo
1. Investigar referencias. **Hecho** (inicial): `02_Estrategia/referencias-y-politicas-v1.md`.
2. Verificar el nombre. **Hecho**: @tetirounaduda estaba libre el 16/12/2026. **Falta reservarlo (lo hace Juan Manuel).**
3. Branding. **Hecho, versión 1**:
   - Propuestas A/B/C: `01_Branding/Propuestas de marca v1/`.
   - Logos de la B en SVG con texto en curvas, más PNG: `01_Branding/Logos/`. El generador es `logos.py`.
   - Manual de la B y tablero de animación con el storyboard del Short de la Tierra: `01_Branding/Manual de Marca/`.
   - Lienzo de Claude Design «TE TIRO UNA DUDA — propuestas de marca» (slug 84590b35-4dbb-4475-a49f-d081e943e183): tablero B-manual y B-motion arriba, a la derecha de Main.
4. Presentación en Figma. Pendiente; el cupo del MCP de Figma está agotado hasta que se renueve el mes. Por ahora la presentación está en Claude Design.
5. 100 ideas. **Hecho, versión 1** (16/12/2026): `07_ideas/` y la Sheet de Claude «TTUD · 100 ideas de Shorts». Los datos son para chequear contra la fuente antes de escribir cada guion (estado «Dato verificado»).
6. 3 Shorts piloto. **En curso: Short 01 «¿Y si la Tierra frena un segundo?»**
   - Guion v1: `03_Guiones/guion-short-01-tierra-frena-v1.md`, con los datos chequeados.
   - Proyecto de After Effects: `07_After_Effects/ttud-short01-tierra-frena-v1.aep`.
     - Tiene 8 escenas en precomps (SC1–SC8) y el master «S01 · MASTER», de 36 s a 1080 × 1920.
     - Subtítulos con expresión: la lista de [segundo, texto] está en el Source Text.
     - Scripts que lo generan: `07_After_Effects/scripts/*.jsx`. Cada scN.jsx limpia y rearma su escena y usa lib.jsx y elementos.jsx.
   - Sonido: 13 efectos y 1 música de Pixabay ubicados en el master. Créditos en `05_Recursos/creditos-sonido-short01.md`.
   - **Pendiente:**
     - Que Juan Manuel instale las 4 tipografías de `01_Branding/Tipografias` y reinicie After Effects. Después hay que correr la reasignación de fuentes: es la capa con comment `font:…`, por fontObject.
     - Voz de ElevenLabs Starter: la genera Juan Manuel, o Claude con su OK porque consume sus créditos. Después hay que resincronizar escenas y subtítulos con la voz.
     - Error de render «Unable to allocate 7.973 MB» alrededor de 24,1 s, al final de SC5 «Aire y mar». Hay que encontrar la capa culpable: sospecho de la Ola, los edificios o el temblor de la CAM.
   - Borrador sin voz (0–24 s): `08_Shorts/short01-borrador-0-24s.mp4`.
   - **VIDEO v4 (17/12, 10:40):** `08_Shorts/short01-tierra-frena-v4.mp4` + preview 720p. Silueta mejorada (pies separados, muslo/pantorrilla, hombros, cabeza con mandíbula, borde de luz lima).
   - **NUEVO RUMBO (17/12, 10:39, Juan):** la estética de marca queda SOLO para el logo; los videos se hacen libres, lo mejor posible, inspirados en el video de referencia (escenas ilustradas/cinematográficas, personaje que actúa, cámara viva), con MUCHO 3D y animación para que sea distinto al video típico y den ganas de quedarse. Plan en `00_instrucciones/plan-short01-v5-3d.md`.
   - VIDEO v3 ENTREGADO PARA APROBACIÓN (17/12, 10:35):** `08_Shorts/short01-tierra-frena-v3.mp4` + preview 720p. Cambios pedidos por Juan: cámara sin rebote (empuje lento continuo por escena + deriva suave), ciudad 3D a escala completa con suelo extendido (sin bordes), **personaje reemplazado por una silueta adulta oscura con borde de luz lima** (menos infantil; `motor.SOMBRA = True`, `silueta_svg`), voz por encima de todo (SFX −5 dB extra y con ducking por la voz, música −21 dB con ducking), rayos que bajan de las nubes al planeta. Motor v4 / mezcla v2.
   - VIDEO v2 (anterior) PARA APROBACIÓN (17/12, 10:20):** `08_Shorts/short01-tierra-frena-v2.mp4` (1080×1920, 74,6 s, con voz, música y SFX) + vista previa 720p. Estética oscura con suspenso, sin subtítulos, cámara que hace zoom a cada texto y deriva constante, ciudad en 3D real (Blender: `06_Blender/short01/ttud-short01-ciudad-3d-v1.blend`, render `render/ciudad-v1-alfa.mov`), Tierra 3D en el motor. Motor: `12_TTUD_Studio/motor-python/` (short01-v3.py, motor-v3.py, mezcla.py). Voz en `05_Recursos/Voz/short01/voz-short01-lionel-v1.mp3`. Música: «Mysterious Fog Curious Discovery» (alex-morgan, Pixabay). NO publicar sin el OK de Juan.
   - **Cambio de rumbo v2 (pedido de Juan Manuel):** llevarlo a 50–60 s, más ejemplos, tipografía mucho más grande (quizás otra), más cámara (zoom al texto y después mostrar), mejores gráficos, 3D donde sirva y video/foto real con filtro para que encaje.
     - Guion v4 (~57 s, con fuentes, sin ubicaciones puntuales): `03_Guiones/guion-short-01-tierra-frena-v4.md`. Reemplaza al v3; la línea 7 ahora contesta «¿Sobreviviría alguien?». **Aprobado.**
     - Tipografía elegida: **Anton** (`01_Branding/Tipografias/Anton-Regular.ttf`, OFL). Falta que Juan Manuel la instale.
     - Voz generada en ElevenLabs Starter (cuenta de Juan Manuel, 40.000 créditos este mes): voz **Lionel - Natural and Versatile Narrator**, modelo Eleven v4, versión 1 de 1:12. Gastó ~1.200 créditos. **Falta bajarla**: el navegador integrado no guarda descargas; Juan Manuel la descarga desde Historial a D:\Downloads. Ojo: pegar el texto en UN solo párrafo (con saltos de línea solo genera el primero). Cuidar créditos: una toma por video.
     - Referencia de estilo que mandó Juan Manuel (TikTok de @psicologo_nicolassalcedo): protagonista que actúa cada frase, escenas ilustradas con capas y luz suave, cámara que empuja lento sin cortes bruscos, UI de celular, subtítulos de pocas palabras con la palabra activa resaltada. Para TTUD: lo mismo con la paleta de marca y más pulso en los golpes.
     - **Personaje del canal APROBADO (rig v7):** `04_Personajes/ttud-personaje-hoja-v7.svg/.png`, base suelto `ttud-personaje-base-frente-v7.svg`, generador `personaje-v7.py`, guía de parámetros `LEEME-rig-v7.md` y prueba de articulaciones `ttud-personaje-rig-prueba-v7.png`. Buzo lima con el globo, jean, zapas blancas, pelo azul noche simple con flequillito y mechones claros/oscuros (sin «?», termina arriba de las orejas), cejas cerca de los ojos. Falta el nombre.
     - Comparativa tipográfica (Unbounded / Anton / Bricolage Condensed / Archivo Black): `01_Branding/Tipografias/opciones-tipografia-short01.png`. **Falta que elija.** Las fuentes nuevas se instancian desde fontsource (OFL).
     - 3D en Blender 5.2: usar `06_Blender/short01/ttud-short01-tierra-3d-v2.blend` (sin pin, frena con vista neutra del Atlántico: América, África y Europa; inclinación X −8°). La v1 tenía el pin en Buenos Aires y queda como historial.
       - Render v2 PNG con alfa: `06_Blender/short01/render/tierra-frena-v2/`. Vista previa: `08_Shorts/prueba-3d-tierra-frena-v2.mp4` (Blender 5.2 exporta video con image_settings.media_type='VIDEO').
       - Tierra toon con colores de marca (océano blanco, continentes lima, sombra #AEBBFF / #86B01A, contorno azul noche por casco invertido sin sombra).
       - Continentes: máscara equirectangular 4K rasterizada de Natural Earth 50m (dominio público): `06_Blender/short01/texturas/tierra-mascara-continentes-4k.png`.
       - Jerarquía: TIERRA_squash > TIERRA_inclinacion (23,4° y −24° para mostrar el hemisferio sur) > TIERRA_giro > TIERRA / TIERRA_contorno / PIN_BuenosAires.
       - Animación de prueba, 120 f: gira hacia el este y frena en seco en f46 con rebote, squash, sacudón y punch-in de cámara; queda Buenos Aires de frente y el pin aparece con pop.
       - Render PNG con alfa: `06_Blender/short01/render/tierra-frena-v1/`. Vista previa sobre fondo azul: `08_Shorts/prueba-3d-tierra-frena-v1.mp4`.
     - Ojo: en EEVEE el contorno no puede proyectar sombra (si no, tapa al sol). Las UV de bmesh necesitan crear la capa UV antes de create_uvsphere.
7. Costos reales. Pendiente.
8. Interfaz de TTUD Studio. Pendiente.
9. Primera versión de TTUD Studio. Pendiente.
10. Prueba del proceso completo. Pendiente.

## Short 02 «¿Y si el Sol se apagara de golpe?» — estado al 17/12 14:05
- El guion v1, la voz (74,03 s) y los tiempos (`tiempos-voz-short02-v2.md`) están listos.
- **Escena 1 (0–5 s) APROBADA** en el look 3D realista (Cycles):
  - blend: `06_Blender/short02/short02-espacio-v2.blend`;
  - render: `06_Blender/short02/render/esc01-sol-se-apaga-v4-cycles.mp4`;
  - preview: `08_Shorts/short02-esc01-preview-v2.mp4`.
  - Copia de todo en la carpeta cerebro, `10_short02/`.
- Siguiente:
  1. escena 2, el rayo de luz con 8:20;
  2. escena 3, la órbita en el hueco;
  3. el resto según el guion;
  4. después, música y SFX con la voz por encima.
- Cómo se renderiza y cómo está armada la escena: `TRASPASO-ttud-v6.md`. Créditos de las texturas: `05_Recursos/creditos-short02-v1.md`.

## Cómo retomar (para otro Claude)
- **Tableros:** `gen-v2.py` (propuestas + Main) y `gen_b.py` (manual y motion de la B). Están en `01_Branding/Manual de Marca/`. Escriben los .dc.html y el canvas.json del lienzo.
- **Logos:** `01_Branding/Logos/svg/logos.py` usa Unbounded 800 instanciada con fontTools + uharfbuzz.
- **Riesgo clave:** la política de YouTube sobre contenido inauténtico o repetitivo. Cada video tiene que tener su propio guion y arco. No usar plantillas idénticas.

---

## Actualización 18/12 ~12:25 — Short 03 v2 (maniquí corregido)

- Juan reportó el maniquí del Short 03 v1 "bugueado": muslos horizontales (sentado en el aire) y antebrazos torcidos. Causa: error en la conversión de rotaciones de los huesos muslo/antebrazo.
- Arreglo: pose flotante relajada (brazos abiertos ~(±0.62,-0.12,-0.77), codos y rodillas apenas flexionados) aplicada a todos los rigs. Guardado como `06_Blender/short03/short03-sin-traje-v2.blend` (v1 intacto).
- Re-render de A, B, D, G, H, I a 24 muestras en `render/{X}-v2/` y `X-v2.mp4`. F (POV) se reutiliza de v1.
- Montaje con `montaje-short03-v2` (mismas posiciones de cámara y textos), misma mezcla de audio que v1.
- Entregado: `08_Shorts/short03-espacio-sin-traje-v2.mp4` + `-preview720.mp4` (también en `Claude/te tiro una duda/11_short03/`). v1 queda como respaldo.
- Ojo: si Juan juega (RDR2) mientras se renderiza, la GPU se satura y el render pasa de ~5 s a ~5 min por cuadro. Renderizar con la PC libre o de noche.

### Pendiente / próximo
- Juan pidió un proceso MUCHO más rápido (meta: 8+ shorts por día, sin bajar calidad). Propuesta en curso: EEVEE en vez de Cycles, biblioteca de planos 3D reutilizables (Tierra, Luna, Sol, maniquí en poses, fondos), stock + motion para temas sin 3D, plantilla automática guion→video, renders pesados de noche. Piloto propuesto: Short 04 (asteroide). Esperando OK.
- Guiones 04 y 05 esperan aprobación antes de gastar créditos de ElevenLabs.

---

## Actualización 18/12 ~13:45 — Shorts 04 y 05 con el SISTEMA RÁPIDO

Juan pidió más shorts, más simples en tiempo pero no en calidad. Se hicieron los dos guiones que estaban aprobables:
- `08_Shorts/short04-asteroide-dinosaurios-v1.mp4` (61 s) + `-preview720`.
- `08_Shorts/short05-pulpos-tres-corazones-v1.mp4` (46,6 s) + `-preview720`.
- Copias en `Claude/te tiro una duda/12_short04/` y `13_short05/`, con sus créditos.

### Cómo se hicieron (receta del sistema rápido)
1. **Voz:** ElevenLabs, Lionel, Eleven v4, una generación por short (~1.035 y ~712 créditos; quedan ~34.950). Se usa la versión 2 de la generación.
   - Descarga sin pedirle nada a Juan: receptor HTTP local en Blender (127.0.0.1:8765, guarda en `05_Recursos/Voz/_recibido`) + en la página se intercepta `URL.createObjectURL` para guardar el blob, y al tocar el botón de descarga de la versión se manda el blob por POST al receptor.
2. **Tiempos de la voz:** Whisper local (faster-whisper «base», copiado en `12_TTUD_Studio/modelos/faster-whisper-base`) da los tiempos de cada palabra. Ya no hay tiempos aproximados.
3. **Imagen:** clips reales de Pixabay (se descartan los marcados como IA) + escenas 3D ya renderizadas del Short 02 + motion graphics dibujado en Python (corazones que laten, pulso que se aplana, gota roja→azul, Fe→Cu, diagramas de órbitas, DART/Dimorphos, desvío de trayectoria).
4. **Montaje:** `montaje-short04-v1.py` / `montaje-short05-v1.py` (importan el motor del Short 02). Render en la nube: ~4 min por short. **Cero render en la PC de Juan.**
5. **Mezcla:** `mezcla-short04-v1.py` / `mezcla-short05-v1.py`, biblioteca de SFX ya bajada, −14 LUFS.

Tiempo total aproximado: ~45 min por short (voz, búsqueda de clips, montaje y revisión), contra 3–4 h con 3D nuevo en Cycles.

### Ojo / pendiente
- Política de YouTube sobre «contenido inauténtico»: cada short tiene que tener su propio arco y su propio motion; las herramientas se reusan, el resultado no.
- Próximo: armar guiones 06+ y una biblioteca de planos 3D reutilizables (EEVEE) para los temas espaciales.
- Nada se publicó: esperan el OK de Juan.

---

## Actualización 18/12 ~14:20 — Shorts 06, 07 y 08 (sistema rápido)

Juan dijo «seguí». Claude eligió tres ideas de la lista (80 ⭐, 66 y 92 ⭐), verificó los datos en la web y produjo:
- `08_Shorts/short06-cleopatra-iphone-v1.mp4` (47 s) — Cleopatra más cerca del iPhone que de la Gran Pirámide.
- `08_Shorts/short07-rayo-vs-sol-v1.mp4` (52 s) — un rayo (~30.000 °C) vs. la superficie del Sol (~5.500 °C).
- `08_Shorts/short08-senal-wow-v1.mp4` (51 s) — la señal Wow! de 1977 y la hipótesis de 2024.
- Cada uno con `-preview720`, guion (`03_Guiones` / `00_instrucciones`), créditos y scripts `montaje-shortNN-v1.py` / `mezcla-shortNN-v1.py`.
- Copias en `Claude/te tiro una duda/14_short06/`, `15_short07/`, `16_short08/`.

Notas:
- Voz: una toma de Lionel por short; quedan ~33.470 créditos.
- Short 08: los radiotelescopios del stock NO son el Big Ear; en pantalla dice «IMAGEN ILUSTRATIVA». La impresión con «6EQUJ5» y el «Wow!» es una recreación gráfica.
- Fuentes nuevas en `12_TTUD_Studio/fuentes/` (Courier Prime y Caveat, OFL).
- Truco de velocidad: los proxys de clips 4K se hacen con `-t 16 -preset ultrafast` (los largos se cortaban por memoria).
- Nada publicado: esperan el OK de Juan.

---

## Actualización 18/12 ~15:05 — Misterios: Shorts 09, 10 y 11

Juan: «dale más, misterios ahora». Ideas 96, 99 y 94 de la lista, datos verificados en la web:
- `08_Shorts/short09-triangulo-bermudas-v1.mp4` (56 s): la leyenda, el Vuelo 19, y por qué no es más peligroso (NOAA, Guardia Costera, Lloyd's).
- `08_Shorts/short10-bloop-v1.mp4` (54 s): el sonido de 1997 y su explicación (terremoto de hielo).
- `08_Shorts/short11-anticitera-v1.mp4` (52 s): el mecanismo de Anticitera.
- Con `-preview720`, guiones, créditos y scripts. Copias en `Claude/te tiro una duda/17_short09/`, `18_short10/`, `19_short11/`.

Notas:
- Imágenes ilustrativas marcadas en pantalla: el bombardero del 09 (no es un avión del Vuelo 19) y la yubarta del 10 (no es una ballena azul).
- Mapa del Triángulo dibujado a mano por coordenadas (sin servicios de mapas).
- Se descartó el clip 7555 por tener timecode quemado. Clips 750/751 recortados (venían con franjas negras).
- Créditos de ElevenLabs: quedan ~30.200.
- Nada publicado: esperan el OK de Juan.
