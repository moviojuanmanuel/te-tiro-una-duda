# Plan Short 01 v5 · producción 3D (17/12/2026)

## Dirección (pedido de Juan)
- La estética de marca (azul/lima) queda solo para el logo y el cierre. El video es libre: lo que mejor se vea.
- Referencia: TikTok de @psicologo_nicolassalcedo → un protagonista que actúa cada frase, escenas con ambiente y luz cinematográfica, cámara que empuja sin cortes bruscos, transiciones suaves.
- Diferencial TTUD: TODO en 3D (Blender, EEVEE) con look cinematográfico estilizado: luz volumétrica, bloom, profundidad de campo, colores de película (atardecer, noche, tormenta), personaje 3D simple y adulto (estilo maniquí/arcilla, sin cara caricaturesca) que actúa.
- Voz y tiempos: la toma de Lionel (72,9 s) y los tiempos de `SEG` en `short01.py`. Sin subtítulos. Textos clave grandes (Anton) compuestos encima, pocos.

## Escenas 3D (Blender, 1080×1920, 30 fps)
1. 0–4,9 · Gancho: el personaje en un mirador de noche mirando la Tierra/cielo; cámara que se acerca; texto «¿Y SI LA TIERRA FRENARA UN SEGUNDO?».
2. 4,9–14,5 · Tierra 3D realista-estilizada girando en el espacio (textura día/noche, atmósfera), línea del ecuador, contador 1.700 km/h; zoom hasta una ciudad donde está el personaje.
3. 14,5–20,8 · Frenazo: todo se sacude, el personaje sale despedido (ragdoll animado), pasa a un avión 3D.
4. 20,8–26 · Ciudad 3D (ya existe base: `06_Blender/short01/ttud-short01-ciudad-3d-v1.blend`) que sale volando, con polvo y escombros.
5. 26–35,4 · Viento: árboles doblados, carteles volando; comparación Patricia 345 vs 1.600 (barras 3D).
6. 35,4–41,5 · Océano 3D con ola gigante (modificador Ocean) y grietas/terremoto.
7. 41,5–50,2 · Polo: el personaje en el hielo, tormenta con rayos desde las nubes.
8. 50,2–61,8 · Tierra quieta: mitad día / mitad noche; océanos que migran a los polos; supercontinente.
9. 61,8–69,8 · Tranqui: el personaje sentado mirando el atardecer; reloj; «1,7 ms por siglo».
10. 69,8–74,6 · Cierre con el logo de marca y «tirame una duda».

## Orden de trabajo
1. Personaje 3D con esqueleto (armature) y poses guardadas (pose library) → hoja de prueba.
2. Escena por escena en un .blend por escena (`06_Blender/short01/v5/escNN.blend`), render a secuencia/mov con alfa o completo.
3. Composición en el motor Python (textos, transiciones, sonido) → `08_Shorts/short01-tierra-frena-v5.mp4`.

## Avance (17/12, 10:55)
- Personaje 3D v1 hecho: `06_Blender/short01/v5/personaje-3d-v1.blend`. Maniquí de arcilla adulto (estilo maniquí de artista, sin cara): 20 huesos en `RIG` (raiz, cadera, columna, pecho, cuello, cabeza, hombro/brazo/antebrazo/mano .L/.R, muslo/pierna/pie .L/.R); piezas pegadas a los huesos (parent BONE). Luz de cine: key cálida (área), rim azul, relleno; mundo casi negro; AgX Medium High Contrast.
- Poses: `pose({hueso: (x°, y°, z°)})` con rotation_mode XYZ. Brazos: Z abre/cierra (L positivo = hacia arriba-afuera). Prueba «volando» renderizada (`pruebas/pj3d-02-volando.png`); ajustar ejes de `raiz` (−X inclina hacia atrás).
- Pendiente inmediato: corregir pelvis (sobresale), manos más grandes, pecho menos cuadrado; armar biblioteca de poses (reposo, rasca cabeza, brazos abiertos, volando, agarrado, manos en la cintura, saluda, miedo, sentado); después escenas 1→10 en Blender.
