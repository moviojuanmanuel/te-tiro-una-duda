# Personaje TTUD · rig v7 (aprobado 16/12/2026)

Generador: `personaje-v7.py`. Llamar a `personaje(x, y, esc, pose={...}, expr='normal', mirar=(dx,dy), viento=0, rot=0, punto_lima=False)`.
Devuelve un grupo SVG con capas con nombre (pierna_izq/der, brazo_izq/der, torso, cabeza, cara) para importar en Illustrator / After Effects.

## Pose (todo opcional)
- `bi` / `bd`: brazo izquierdo / derecho = (hombro°, codo°). 0 = colgando; positivo = hacia AFUERA del cuerpo (espejado solo); 90 = horizontal; 180 = arriba. Codo positivo dobla hacia afuera, negativo hacia el cuerpo.
- `ik_bi` / `ik_bd`: (x, y, codo) para poner la mano en un punto exacto (coordenadas del personaje: pies en 0,0, cabeza en 0,-462). `codo` = True (abajo), False (arriba), 1 / -1 (hacia ese lado).
- Capa del brazo: automática (si la mano cae sobre el buzo, el brazo va delante). Forzar con `frente` (der) / `frente_bi` (izq) = True/False.
- `abierta_bi` / `abierta_bd`: mano abierta (saludo, pánico).
- `pi` / `pd`: piernas = (cadera°, rodilla°) en ángulos de pantalla (positivo = hacia la derecha), para que caminar y correr usen el mismo plano.
- `mira`: -1 / 1 orienta las dos zapatillas hacia ese lado (caminar, correr, sentado). 0 = de frente.
- `cabeza_rot`: inclinación de la cabeza en grados (pivote en el cuello).

## Expresiones
`normal`, `curioso`, `sorpresa`, `miedo`, `piensa`, `risa`, `feliz_abierto`. `mirar=(dx, dy)` mueve las pupilas (±10).

## Probado
Ver `ttud-personaje-rig-prueba-v7.png`: brazos de 0 a 180°, codos ±120°, brazos cruzados, IK a cabeza / cintura / pecho, caminar, correr, saltar, sentado e inclinación de cabeza.
Reglas que se arreglaron: el pelo termina arriba de las orejas; las mangas tienen contorno verde oscuro para leerse delante del buzo; las cejas no se meten en el flequillo en ninguna expresión.
