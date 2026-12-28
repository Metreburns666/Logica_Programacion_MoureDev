# <img src="./cabecera-curso.svg" width="100%" alt="Clase 07 — Cadenas de caracteres">

28/12/2026 · Fundamentos · [Reto #04](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/04%20-%20CADENAS%20DE%20CARACTERES/ejercicio.md) · Dificultad media

Clase completada. Modelo de Brais Moure (MoureDev Campus), conservado con atribución. Práctica propia sin verificar.

<a name="qué-cambia-al-transformar-un-texto"></a>
<img src="./descripcion-1.svg" width="100%" alt="¿Qué cambia al transformar un texto? · Una cadena de Python es una secuencia inmutable de puntos de código Unicode. Al aplicar strip() o replace(), hay que usar el resultado para ver el cambio. La cadena de partida conserva su valor.">

<!-- Fuente de la tarjeta
## ¿Qué cambia al transformar un texto?

Una cadena de Python es una secuencia inmutable de puntos de código Unicode. Al aplicar `strip()` o `replace()`, hay que usar el resultado para ver el cambio. La cadena de partida conserva su valor.
-->

| Operación del modelo | Resultado | Qué observar |
| --- | --- | --- |
| `"Python"[2:6]` | `"thon"` | El inicio se incluye y el final se excluye. |
| `"Python".split("t")` | `["Py", "hon"]` | El separador desaparece. |
| `"t".join(["Py", "hon"])` | `"Python"` | El separador se inserta entre elementos. |
| `"Hola".find("x")` | `-1` | Usar ese valor como índice devolvería la última letra. |

El ejercicio principal también muestra concatenación, repetición, longitud, pertenencia, cambios de mayúsculas, prefijos, sufijos, conteo, interpolación y conversiones. El recorrido carácter por carácter aparece dentro del extra.

## Extra y casos de prueba

Un palíndromo se lee igual en ambos sentidos. Dos anagramas comparten letras y cantidades. Para el isograma, el profesor exige que todas las letras presentes tengan la misma frecuencia.

| Entrada | Resultado observado |
| --- | --- |
| `radar` y `python` repetido cuatro veces | La primera es palíndroma. La segunda es isograma porque cada letra aparece cuatro veces. |
| `amor` y `roma` | Son anagramas e isogramas. Ninguna es palíndroma. |
| `Ana` y `ana` | Solo la segunda es palíndroma. El modelo distingue mayúsculas. |
| `sol` y `sol` | Da anagrama aunque el enunciado pide palabras diferentes. |
| `aabb` y `ab` | Ambas son isogramas. Las frecuencias impiden que sean anagramas. |
| `a` y `b`, luego `á` y `a` | Cada letra aislada es palíndroma e isograma. Cada par da falso para anagrama. |
| Cadena vacía en cualquiera de las posiciones junto a `sol` | Se produce `IndexError` al consultar `values[0]` sin frecuencias. |

La ejecución y los nueve pares se comprobaron en Python 3.12.16. Los dos errores esperados describen límites del modelo.

## Mejoras para la práctica propia

- Validar entradas vacías y palabras iguales antes de analizar. Decidir si se ignoran mayúsculas, espacios y tildes.
- Separar los cálculos de la impresión para probar resultados sin capturar la consola.
- Legibilidad y PEP 8. Usar nombres descriptivos en lugar de `l1`, dividir la línea original 103 de 81 caracteres y corregir «lenguje» en los mensajes. El original se conserva.

## Aplicación en Django REST Framework

Para validar un alias, recortar espacios exteriores y rechazar un valor que quedó vacío. Si la API ignora mayúsculas al comparar, conservar el nombre visible y usar una clave de comparación coherente con la restricción de unicidad. Probar qué sucede al registrar `" Lucas "` y después `"lucas"`.

[Modelo original](modelo_mouredev.py) · [Fundamentos](../README.md) · [Índice](../../README.md)
