# <img src="./cabecera-curso.svg" width="100%" alt="Clase 09 — Recursividad">

29/12/2026 · Fundamentos · [Reto #06](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/06%20-%20RECURSIVIDAD/ejercicio.md)

Clase completada · [Solución propia de Lucas Metrebian](Metreburns666.py) · [Modelo de Brais Moure, MoureDev Campus](modelo_mouredev.py)

<img src="./descripcion-1.svg" width="100%" alt="¿Cuándo termina una llamada recursiva? El caso base devuelve el control a quien hizo la llamada. Cada paso reduce el problema. Al volver, se completan las operaciones pendientes, como las multiplicaciones del factorial.">

## Consigna

Imprimir del 100 al 0 mediante recursividad. Como extras, calcular el factorial de un número y obtener un término de Fibonacci por su posición.

## Cómo se resuelve una llamada
El caso base termina una rama sin hacer otra llamada. En el caso recursivo, el argumento se acerca a ese límite. Cada llamada conserva sus variables y las operaciones que todavía tiene que completar.

- **Cuenta regresiva.** La función imprime antes de volver a llamarse. Imprime el 0 y la llamada con −1 termina sin imprimir. En total salen 101 números.
- **Factorial.** Para calcular 3!, quedan pendientes las multiplicaciones de 3, 2 y 1. Cuando 0! devuelve 1, se resuelven en orden inverso y el resultado es 6.
- **Fibonacci.** Cada término a partir del índice 2 suma los dos anteriores. En F(5) aparecen F(4) y F(3). Como F(4) vuelve a pedir F(3), hay trabajo repetido.

## ¿Por qué la misma posición da dos resultados?
Lucas usa índices desde 0. Brais Moure (MoureDev Campus) numera los términos desde 1. Ambos generan 0, 1, 1, 2, 3, 5, 8, 13. El enunciado no fija el origen.

- En la práctica propia, F(7) = F(6) + F(5) = 8 + 5 = **13**.
- En el modelo, la posición 7 vale **8** y la 8 vale **13**.

## Verificación y límites
La salida de la práctica termina en 0, 120 y 13. Se comprobó la secuencia completa y se contrastaron los factoriales de 0 a 20 con `math.factorial`. Los 21 términos de Fibonacci coincidieron con una sucesión calculada por iteración y con el modelo desplazado una posición.

- Con −1, `factorial` imprime un aviso y devuelve 0. Ese 0 es una señal de error.
- Con −1, `poss_fibonacci` imprime un aviso y devuelve implícitamente `None`, aunque declara `-> int`. El índice 0 sí es válido.
- Como mejora separada, se puede lanzar `ValueError` para negativos y documentar el dominio. También conviene quitar el espacio antes del paréntesis de la segunda llamada, separar funciones con dos líneas en blanco y simplificar `factor = factorial(5)`.
- La cuenta y el factorial usan una cantidad lineal de llamadas. Fibonacci sin memoria caché hace una cantidad exponencial de llamadas. Guardar los resultados evita repetir ramas. La profundidad de la pila sigue creciendo con el índice.

## Aplicación en backend
Para armar el menú de categorías de una tienda, cada categoría reúne los resultados de sus hijas. Una categoría sin hijas devuelve una lista vacía de subcategorías. En Django conviene cargar las relaciones en bloque para evitar una consulta por nodo y detectar ciclos en la ruta actual. Para árboles muy profundos se puede usar una pila explícita.

## Ejecutar desde la carpeta de la clase

```bash
python Metreburns666.py
python modelo_mouredev.py
```

El modelo usa la posición 5 como ejemplo de Fibonacci y muestra 3. La práctica usa el índice 7 y muestra 13.

[Fundamentos](../README.md) · [Machete](../../MACHETE_PYTHON.md) · [Curso](../../README.md)
