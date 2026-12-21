# TRASPASO TTUD v6 — 17/12 14:00 (reemplaza al v5; el v4 sigue valiendo para todo lo anterior)

## Short 02 — escena 1 con iluminación realista (pedido: «que sea mucho más real»)
Blend nuevo: `06_Blender/short02/short02-espacio-v2.blend` (el v1 queda como estaba, en EEVEE).

### Render
- Motor: Cycles con GPU OptiX (RTX 5050).
- 64 muestras, denoise OptiX, 100 %, unos 2 s por cuadro.
- La placa tiene poca memoria: con texturas de 8K se queda sin memoria. Usar las copias `4k_*` (Sol y Luna en 2K).
- Renderizar en tandas de ~75 cuadros a PNG:
  - `bpy.ops.render.render(animation=True)` con temp_override de la ventana.
  - Una llamada al MCP de Blender corta a los ~5 min, pero Blender sigue trabajando; después revisar la carpeta.
  - Con `INVOKE_DEFAULT` el render se cancela solo: NO usarlo.
- Encode a mp4 dentro de Blender:
  - escena temporal con el secuenciador (`ed.strips.new_image` y `elements.append`);
  - FFMPEG H264 PERC_LOSSLESS, view transform Standard.
- Salidas:
  - cuadros en `render/esc01-v4/`;
  - video en `render/esc01-sol-se-apaga-v4-cycles.mp4`;
  - preview con voz en `08_Shorts/short02-esc01-preview-v2.mp4`.

### Escena
- Texturas de Solar System Scope (CC BY 4.0) en `05_Recursos/Texturas/espacio/`. Créditos en `05_Recursos/creditos-short02-v1.md`.
- **Interruptor del Sol**: la propiedad de escena `sc["sol_on"]` (0–1) con keyframes.
  - Los shaders la leen con un nodo Attribute de tipo VIEW_LAYER, nombre `sol_on`.
  - La energía de la luz SUN usa un driver: `5*s`.
  - Parpadeo en los frames 110–115 y apagado en el 117.
- **TIERRA**, material `tierra_real`:
  - day map;
  - rugosidad según el specular map, para que el océano brille;
  - luces de ciudad (night map × naranja, intensidad 7 × noche);
  - noche = 1 − sol_on × lado iluminado, donde el lado iluminado sale de la normal · dirección hacia el Sol.
- **NUBES** (escala 1.006) y **ATMOSFERA** (escala 1.022) son hijas de TIERRA.
  - La atmósfera es emisión azul solo en el borde (facing^2.2) y solo del lado iluminado; transparente y sin caras traseras.
- **SOL**, material `sol_real`: textura desaturada, oscurecimiento en el borde, emisión 45 × sol_on.
- **LUNA**, material `luna_real`.
- **Mundo**: Vía Láctea visible solo para la cámara (no ilumina la escena).
- **Glare**: Fog Glow, Size 1, Threshold 2, Strength 0.6. Con Bloom aparecía un halo cortado en forma de caja.
- **Cámara**: lente 50 (con 28 se deformaban las esferas); push en y de 0 a 3.
- La dirección de la luz es artística: (0.9, 0.05, −0.45).
- Los objetos se ubican en pantalla con un helper que usa `view_frame` (ver BITÁCORA).

## Próximo
Esperar el OK del usuario sobre la escena 1 v4. Después:
1. Escena 2: rayo de luz y 8:20.
2. Escena 3: órbita en el hueco.
3. Seguir con `tiempos-voz-short02-v2.md`.
Usar este mismo look realista en todo el video.
