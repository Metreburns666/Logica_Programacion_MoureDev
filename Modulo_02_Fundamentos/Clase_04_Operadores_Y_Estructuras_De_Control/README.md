# <img src="./cabecera-curso.svg" width="100%" alt="Clase 04 — Operadores y estructuras de control">

**18/12/2026 · Fundamentos · Reto #01 · Python**

[Enunciado oficial](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/01%20-%20OPERADORES%20Y%20ESTRUCTURAS%20DE%20CONTROL/ejercicio.md)

<a name="de-una-expresión-a-una-decisión"></a>
<img src="./descripcion-1.svg" width="100%" alt="De una expresión a una decisión · Un operador transforma o compara valores. Una estructura de control determina qué instrucciones se ejecutan, cuántas veces y qué ocurre ante un error.">

<!-- Fuente de la tarjeta
## De una expresión a una decisión

Un operador transforma o compara valores. Una estructura de control determina qué instrucciones se ejecutan, cuántas veces y qué ocurre ante un error.
-->

| Familia | Qué permite observar |
| --- | --- |
| Aritmética | Con 10 y 3, `//` da 3 y `%` da 1. El resto sirve para probar divisibilidad. |
| Comparación | `==` compara valores. Los límites inclusivos se expresan con `<=` o `>=`. |
| Lógica | `and` exige que se cumplan todas las condiciones. `or` acepta la primera verdadera. `not` invierte el valor de verdad. |
| Asignación | `/=` usa división real. Al dividir 22 por 2 el resultado es `11.0`, aunque no haya resto. |
| Identidad | `is` comprueba si dos nombres apuntan al mismo objeto. Dos listas distintas pueden tener igual contenido. |
| Pertenencia | `in` busca elementos o subcadenas. En un diccionario consulta las claves. |
| Bits | `10 & 3` conserva los bits comunes y da 2. `10 \| 3` da 11. `^` selecciona diferencias, `~` invierte bits y los desplazamientos mueven posiciones. |

## Flujo de ejecución

- **Condicionales.** Python evalúa las ramas en orden y ejecuta solo la primera que se cumple. Con el valor `Lucas` se llega al `else`.
- **Iteración.** El `for` consume un iterable. El `while` vuelve a comprobar una condición y necesita que algo la haga falsa. En el ejercicio ambos imprimen de 0 a 10.
- **Excepciones.** La división por cero interrumpe el bloque `try`. El manejador recibe el error y `finally` se ejecuta al salir, incluso si el error se propaga.

## Extra opcional y comprobación

`range(10, 56)` incluye el 55 porque el límite superior queda fuera. De los 23 pares se descartan ocho múltiplos de 3 y el 16. Quedan **14 valores**, en orden y sin repeticiones.

```text
10 14 20 22 26 28 32 34 38 40 44 46 50 52
```

El 10 prueba el límite inferior, el 16 prueba la exclusión específica y el 54 queda fuera por divisibilidad. El 55 pertenece al intervalo pero es impar.

## Revisión del original

La ejecución con Python 3.12.16 completó las tres categorías de control y el extra. En el ejemplo de `or` el texto dice 13 y el cálculo compara con 14. El segundo término verdadero oculta la diferencia. Conviene imprimir la expresión evaluada, capturar `ZeroDivisionError` y usar comentarios para separar secciones. Estas sugerencias se mantienen fuera del original.

## Aplicación en backend

Para autorizar un pedido, primero se comprueba que el usuario esté autenticado y luego que tenga permiso. El cortocircuito de `and` evita evaluar la segunda condición cuando falla la primera. Al procesar cantidades, conviene distinguir un dato inválido de un fallo interno para responder con el error adecuado.

[Solución original](Metreburns666.py) · [Fundamentos](../README.md) · [Machete](../../MACHETE_PYTHON.md)
