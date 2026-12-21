# BITÁCORA — TE TIRO UNA DUDA

## 16/12/2026
- Se creó la carpeta del proyecto con la estructura 01_Branding … 13_Estadisticas y un LEEME en cada una.
- Se hizo la investigación inicial de competidores y de la política de YouTube, y se verificó el nombre: libre en las tres plataformas.
- Se hicieron las tres propuestas de marca (A Lanzada, B Globo, C Encastre), cada una aplicada a:
  - identidad: logo, isotipo, paleta, tipografía, categorías y firma sonora;
  - redes: banner de YouTube con zona segura, foto de perfil y marca de agua;
  - 2 miniaturas;
  - 2 fotogramas de Short con zonas de interfaz.
- Ajustes después de revisar: subtítulos de los Shorts dentro de la zona segura, ilustraciones más chicas, miniaturas sin superposiciones y foto de perfil C circular.
- Se exportó todo a `01_Branding/Propuestas de marca v1/`.

## 16/12/2026 (tarde)
- Juan Manuel eligió la **propuesta B «Globo»**. La marqué como ELEGIDA en el tablero Main.
- Juan Manuel pidió la dirección de animación: todo se mueve, cámara viva, mezcla de gráfico y material real, sonidos de bancos gratuitos y videos muy trabajados. Quedó escrita en `02_Estrategia/direccion-de-animacion-v1.md`, con una copia en `Manual de Marca`.
- Logos de la B en SVG con el texto en curvas y PNG @2x: principal en color, transparente, positivo, mono blanco y mono negro con «duda» calada, horizontal, 3 isotipos y foto de perfil.
- Tableros nuevos en el lienzo:
  - **B-manual**: versiones del logo, proporción de color, jerarquía tipográfica y reglas.
  - **B-motion**: 7 reglas, storyboard de 6 cuadros del Short de la Tierra con cámara, movimiento y sonido, y las 5 capas vivas.
- Exporté el PDF del manual de la B: `01_Branding/Manual de Marca/ttud-manual-de-marca-B-v1.pdf`.
- Siguiente paso: las 100 ideas.

## 16/12/2026 (noche)
- Se creó la copia en el segundo cerebro: `D:\Desktop\Claude\te tiro una duda\`, con la foto de perfil, los logos, el manual, la dirección de animación y las propuestas. También se agregó al LEEME general de `Claude`.
- Se exportaron las 2 miniaturas de la B como archivos sueltos de 1280 × 720 (JPG y PNG) en `04_miniaturas` y en el proyecto (`10_Miniaturas`). Se corrigió «Tierra» con mayúscula.
- Banner de YouTube de la B a tamaño real, 2560 × 1440, con zonas seguras para celu, compu y TV, en `05_banner` y en el proyecto (`01_Branding/Recursos Graficos`).
- Canal de YouTube creado: https://www.youtube.com/@TeTiroUnaData, ya con la descripción. Ojo: el nombre y el handle quedaron «Data» en lugar de «Duda». Se le avisó a Juan Manuel.
- Se armaron las 100 ideas de Shorts con el reparto del brief: 40 «Qué pasaría si», 30 curiosidades, 20 historias y 10 misterios. Cada idea tiene título, dato clave, idea visual, fuente para chequear y estado. Hay 10 marcadas con ⭐. Están en la Sheet de Claude y en .xlsx y .csv en `07_ideas`, y también en el proyecto (`03_Guiones`).
- Short 01:
  - Guion con datos verificados (Astronomy.com, Space.com, Goethe-Institut).
  - Juan Manuel eligió ElevenLabs Starter para la voz (lo paga él) y armarlo en su After Effects.
  - Se armaron las 8 escenas y el master por scripts.
  - Los sonidos se bajaron de Pixabay con curl desde After Effects, porque los navegadores no pudieron descargar.
  - Render de prueba: anda bien hasta 24 s y después falla por memoria.

## 16/12/2026 (noche, más tarde) — Short 01 v2
- Juan Manuel pidió rehacer el Short 01 a 50–60 s, con más explicación y ejemplos, tipografía más grande (quizás otra), más zoom de cámara sobre el texto, mejores gráficos, 3D y video/foto real con filtro.
- Investigación: velocidad de giro, inercia del aire y del agua, vientos vs. Patricia (345 km/h), polos, Tierra quieta (día = año, océanos a los polos, modelo Esri), freno natural de 1,7 ms por siglo. Guion v2 con fuentes en `03_Guiones/guion-short-01-tierra-frena-v2.md`.
- Comparativa de 4 tipografías en tamaño gigante sobre fondo de marca.
- Primer 3D en Blender 5.2: Tierra toon de marca con continentes reales (Natural Earth), pin en Buenos Aires y frenazo con squash y cámara. Render de prueba y vista previa en video.
- Pendientes: OK del guion v2, elección de tipografía, voz ElevenLabs, instalar fuentes, error de memoria del render de After Effects.

## 16/12/2026 (22:34) — Sin ubicaciones puntuales
- Juan Manuel pidió no poner nunca una ubicación puntual porque el canal va dirigido a todo el mundo.
- Guion v3: se sacó Buenos Aires. Ahora dice «vos también vas a cientos de km/h» (vale para casi toda la población: a 60° de latitud son ≈ 835 km/h) y el supercontinente ecuatorial en lugar de la inundación al sur de BA.
- Blender v2: sin pin y con el frenazo en una vista neutra del Atlántico. Nuevo render PNG con alfa y vista previa en video.

## 16/12/2026 (23:00) — ¿Sobrevivirían los humanos?
- Juan Manuel preguntó si sobrevivirían los humanos. Investigado: casi nadie; cerca de los polos se aguanta el golpe, pero después vienen tormentas y el aire se redistribuye (Live Science, ScienceAlert, Gizmodo).
- Guion v4: la línea 7 pasa a ser «¿Sobreviviría alguien? Casi nadie. Solo quien esté cerca de los polos aguantaría el golpe… y después tendría que sobrevivir a todo lo demás.»

## 16/12/2026 (23:10–23:50) — Voz, referencia y personaje
- Guion v4 aprobado; tipografía Anton. Voz generada con Lionel (Eleven v4), 1:12; falta descargarla.
- Juan Manuel mandó un video de referencia y pidió un personaje propio «incluso mejor». Hoja de personaje v1 con base, 3 poses (saluda, sale volando, piensa), 6 expresiones y paleta.

## 16/12/2026 (23:40–23:58) — Personaje aprobado
- Iteraciones con Juan Manuel: brazos (espejo, manga con codo y puño, IK), pelo sin «?», más simple, flequillito, mechones claros y oscuros, pelo que no atraviesa las orejas, cejas más cerca de los ojos.
- Pidió corroborar todas las articulaciones: prueba con 16 poses. Se arregló la capa automática del brazo (delante del buzo cuando la mano cae encima), el contorno verde oscuro de la manga, la dirección de las zapatillas al caminar (`mira`) y se sumó la inclinación de cabeza.

## 17/12/2026 — Short 01 v2
- Juan pidió (00:10–00:28): estética más oscura y con suspenso pero divertida, sin subtítulos, más movimiento y zoom de cámara al texto, más 3D y buena producción. Bajó la voz a D:\Downloads.
- Hecho: fondo noche con foco, estrellas, viñeta y grano; Tierra azul profundo con halo; cámara con zoom a cada texto + deriva; textos que flotan; ciudad 3D en Blender que sale volando; música de suspenso de Pixabay bajada desde Blender; mezcla voz + música con ducking + 33 SFX a −14 LUFS aprox.
- Entregado `08_Shorts/short01-tierra-frena-v2.mp4` para aprobación.

## 17/12/2026 10:22–10:35 — Short 01 v3
- Juan: zoom sin rebote y hacia lo que se muestra; en la ciudad se veían los bordes; el personaje se siente infantil → usar una figura humana simple tipo sombra; voces por encima de efectos; rayos estaban en el agua.
- Hecho todo eso y entregado `08_Shorts/short01-tierra-frena-v3.mp4`. El personaje caricatura queda para otros usos (04_Personajes).

## 17/12/2026 10:33–10:45 — v4 y nuevo rumbo
- Silueta mejorada (pies, proporciones) → v4 entregado.
- Juan: salir de la estética de marca en los videos (solo el logo queda), hacer el mejor video posible, estilo del video de referencia, mucho 3D y animación, dedicarle tiempo al personaje.

## 17/12/2026 10:43–10:55 — Short 02
- Juan pidió seguir con otra pregunta: elegida la idea 6 «¿Y si el Sol se apagara de golpe?». Investigación (IFLScience, EarthSky, Popular Science, Live Science), guion v1 aprobado, voz generada (Lionel, 1.163 créditos) y bajada por Juan (toma de 74,03 s). Tiempos medidos. Traspaso escrito para seguir en un chat nuevo.

## 17/12/2026 12:30–14:05 — Short 02, escena 1 en 3D realista
- Primera versión en EEVEE (Sol, Tierra toon y Luna; el Sol parpadea y se apaga en «de golpe»): `08_Shorts/short02-esc01-preview-v1.mp4`.
- Juan: «guarda con la iluminación, que sea mucho más real».
- Rehecha en Cycles con OptiX, con texturas reales de Solar System Scope (CC BY 4.0, reducidas a 4K por memoria de la GPU):
  - Tierra con nubes, océano que brilla, luces de ciudad y atmósfera en el borde iluminado;
  - Sol blanco con Fog Glow, Luna con textura y Vía Láctea de fondo;
  - lente de 50 mm.
- Entregado `08_Shorts/short02-esc01-preview-v2.mp4`. **Juan: «me encantó»**: este look realista queda para todo el Short 02.
- Detalles técnicos en `TRASPASO-ttud-v6.md`.


## 18/12/2026 01:30–05:00 — Short 02 completo + arranque del Short 03 (Claude, de noche, Juan durmiendo)
- Juan pidió (01:27): seguir con el Short 02 toda la noche, con el look realista mezclado con motion; después las próximas ideas; ElevenLabs al final cuidando créditos (meta: ~10 Shorts/día + largos).
- **Short 02 terminado (v1):** `08_Shorts/short02-sol-se-apaga-v1.mp4` (74,5 s). Escenas 3D nuevas s02–s07 en `short02-espacio-v4.blend` (copia nueva), clips reales de Pixabay gradeados para plantas, océanos, «¿y nosotros?» y amanecer, tipografía Anton blanco/lima, contadores (8:20 → 0:00, 30 km/s, −18/−73 °C, 5.000 millones), escarcha, cierre con logo. Música «Space Ambient» (Pixabay) con hueco total en «noche». −14 LUFS.
- Montaje por script en Python (`12_TTUD_Studio/motor-python/montaje-short02-v1.py` + `mezcla-short02-v1.py`), ~3 min por render completo en la nube.
- Error mío: al renderizar la escena 2 pisé los cuadros f_0151–f_0228 de una prueba anterior en `render/esc02-v1/` (el video de esa prueba quedó intacto).
- **Short 03 «¿Y si quedaras en el espacio sin traje?»:** idea 19 de la lista (⭐). Guion v1 con fuentes, voz generada una vez (~926 créditos; quedan ~36.700) y bajada sin intervención de Juan (receptor local en Blender). Escenas 3D con el maniquí sobre la Tierra realista; montaje y mezcla armados con el mismo motor.
- Detalle técnico en `TRASPASO-ttud-v7.md`.

## 18/12/2026 04:45 — Short 03 terminado (v1)
- `08_Shorts/short03-espacio-sin-traje-v1.mp4` (60 s) + preview 720p. Maniquí 3D flotando sobre la Tierra realista, clips reales (pava hirviendo, buceador), tramo 1966 en blanco y negro con grano de película, cuenta 15→0 con visión de túnel, cierre con logo. Música «Atmospheric Cinematic» (Pixabay). Para aprobar; NO publicar sin el OK de Juan.
- Render 3D: escenas A, B, D, F, G, H, I de `06_Blender/short03/short03-sin-traje-v1.blend` → `06_Blender/short03/render/X-v1.mp4` (32 muestras, ~5 s por cuadro).
- Montaje: `12_TTUD_Studio/motor-python/montaje-short03-v2.py` (usa `montaje-short02-v2.py`, que suma encuadre horizontal `cx` y destellos configurables). Mezcla: `mezcla-short03-v1.py`.
- Pendiente para la mañana: que Juan vea los Shorts 02 y 03; aprobar los guiones 04 (asteroide) y 05 (pulpos) antes de gastar créditos de voz.
- Ojo: los textos del Short 03 se ubicaron con tiempos de voz aproximados (sin escuchar); revisar sincronía al verlo.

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
