# <img src="./cabecera-curso.svg" width="100%" alt="Clase 08 — Valor y referencia">

28/12/2026 · Fundamentos · [Reto #05](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/05%20-%20VALOR%20Y%20REFERENCIA/ejercicio.md) · Dificultad fácil

Clase completada. Modelo de Brais Moure (MoureDev Campus) conservado con atribución. Práctica independiente pendiente.

<img src="./descripcion-1.svg" width="100%" alt="¿Qué cambia al pasar un objeto a una función? · En Python, cada parámetro empieza apuntando al objeto del argumento. Reasignar el parámetro cambia qué objeto usa la función. Si modificás una lista compartida, el cambio también se ve desde afuera.">

<!-- Fuente de la tarjeta
## ¿Qué cambia al pasar un objeto a una función?

En Python, cada parámetro empieza apuntando al objeto del argumento.
Reasignar el parámetro cambia qué objeto usa la función. Si modificás
una lista compartida, el cambio también se ve desde afuera.
-->

## Obligatorio · Asignaciones y funciones

Python usa el mismo mecanismo para todos los argumentos. Los términos «por valor» y «por referencia» del reto sirven para comparar efectos visibles. La clave es distinguir entre **reasignar un nombre** y **modificar un objeto**.

| Operación del modelo | Qué se observa | Por qué |
| --- | --- | --- |
| `my_int_b = 20` | `a` conserva 10 y `b` vale 20 | El nombre `my_int_b` pasa a apuntar a otro entero. |
| `my_list_b.append(30)` | Ambas variables muestran [10, 20, 30] | Las dos apuntan a una misma lista. |
| `my_int_func(my_int_c)` | Se imprime 20 dentro y 10 fuera | La asignación cambia el parámetro local. |
| `my_list_func(my_list_c)` | Las tres impresiones muestran [10, 20, 30, 40] | Los dos `append` modifican la misma lista. |

Una lista también se puede reasignar localmente. Si una función ejecuta `items = []`, la lista del llamador queda intacta. Con `items.clear()`, esa lista queda vacía.

## Extra · ¿Qué se conserva al intercambiar?

| Función | Variables originales después de la llamada | Valores devueltos |
| --- | --- | --- |
| `value` | 10 y 20 | 20 y 10 |
| `ref` | [10, 20] y [30, 40] | [30, 40] y [10, 20] |

Ambas funciones intercambian nombres locales y devuelven una tupla. En el segundo caso, `my_list_g is my_list_f` da `True`. Agregar un elemento a `my_list_g` después del intercambio también cambia lo que se ve desde `my_list_f`.

## Pruebas y mejoras para la práctica

Se verificaron las 13 líneas de salida y seis pares adicionales. Los enteros incluyeron cero con un negativo y dos valores iguales. Las listas incluyeron dos vacías, dos distintas con igual contenido, una anidada con otra vacía y una única lista pasada dos veces. En este último caso, ambos resultados apuntan al mismo objeto.

El modelo respeta la separación entre funciones de nivel superior y usa nombres en minúsculas con guiones bajos. Para una versión propia, usar nombres que indiquen la intención, como `intercambiar_listas`, y separar las pruebas de las impresiones. La variable temporal hace visible cada paso del intercambio.

## Aplicación en Django REST Framework

Si dos validaciones reciben la misma lista de etiquetas, ordenarla con `sort()` en la primera cambia el orden que recibe la segunda. Usar `sorted(etiquetas)` permite trabajar con otra lista y conservar el orden de entrada. Si hay diccionarios dentro, ambas listas siguen compartiendo esos diccionarios.

[Modelo de Brais Moure](Metreburns666.py) · [Fundamentos](../README.md) · [Índice](../../README.md) · [Machete](../../MACHETE_PYTHON.md)
