# ESTADO — TE TIRO UNA DUDA

_Última actualización: 16/12/2026 (v3; v1 y v2 quedan como historial)._

## Decisiones tomadas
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
5. 100 ideas. **Siguiente.**
6. 3 Shorts piloto. Pendiente. El primero es «¿y si la Tierra frena un segundo?», con su storyboard ya armado.
7. Costos reales. Pendiente.
8. Interfaz de TTUD Studio. Pendiente.
9. Primera versión de TTUD Studio. Pendiente.
10. Prueba del proceso completo. Pendiente.

## Cómo retomar (para otro Claude)
- **Tableros:** `gen-v2.py` (propuestas + Main) y `gen_b.py` (manual y motion de la B). Están en `01_Branding/Manual de Marca/`. Escriben los .dc.html y el canvas.json del lienzo.
- **Logos:** `01_Branding/Logos/svg/logos.py` usa Unbounded 800 instanciada con fontTools + uharfbuzz.
- **Riesgo clave:** la política de YouTube sobre contenido inauténtico o repetitivo. Cada video tiene que tener su propio guion y arco. No usar plantillas idénticas.
