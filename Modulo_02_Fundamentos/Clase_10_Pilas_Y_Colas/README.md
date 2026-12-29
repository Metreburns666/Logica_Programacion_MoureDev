# <img src="./cabecera-curso.svg" width="100%" alt="Clase 10 — Pilas y colas">

29/12/2026 · Fundamentos · Reto #07 · [MoureDev Campus](https://campus.mouredev.pro/courses/logica-programacion)

Clase completada · [Modelo de Brais Moure](Metreburns666.py) · Práctica independiente pendiente.

<img src="./descripcion-1.svg" width="100%" alt="¿Qué elemento sale primero? Entran A, B y C en ese orden. La pila devuelve C porque fue el último en entrar. La cola devuelve A porque fue el primero en llegar.">

## Consigna

Implementar la inserción y extracción de elementos de una pila y una cola con listas. Los extras simulan el historial de un navegador y una impresora compartida.

## ¿Qué elemento sale primero?

Si entran A, B y C, una pila devuelve C, B y A (LIFO). Una cola devuelve A, B y C (FIFO). Ambas reciben elementos con `append()`. Lo que cambia es el extremo por el que se retiran.

| Operación | Pila | Cola con lista |
| --- | --- | --- |
| Consultar sin retirar | `pila[-1]` | `cola[0]` |
| Retirar y devolver | `pila.pop()` | `cola.pop(0)` |
| Después de una extracción | A, B | B, C |

El modelo primero lee el elemento y lo borra con `del`. Después usa `pop` para hacer ambas cosas en una operación. Si la lista está vacía, consultar o extraer por índice produce `IndexError`. Los dos programas interactivos comprueban la longitud antes de retirar elementos.

## Qué se comprobó en el modelo

- **Ejercicio obligatorio.** Al ingresar 1, 2 y 3, la pila entrega 3 y 2 y conserva 1. La cola entrega 1 y 2 y conserva 3.
- **Navegador.** Con A → B → atrás → adelante se ve A → B → A → A. El enunciado pide recuperar B. Al retroceder se descarta B y la rama de `adelante` contiene `pass`. Al retroceder sin historial se muestra el inicio.
- **Impresora.** Con uno → dos → imprimir se imprime uno y queda dos. Cada orden procesa un solo documento. Si la cola está vacía, la orden deja la cola vacía sin lanzar una excepción.
- **Salida.** El modelo añade `salir`. La primera vez termina el navegador y abre la impresora. La segunda termina el programa.

## Mejoras para practicar por separado

Para avanzar después de retroceder, se puede guardar la página descartada en una segunda pila. Si se visita una página nueva, se limpia la pila de avance. Una prueba útil es A → B → atrás → C → adelante. La última página debe seguir siendo C.

En una revisión de estilo, `if stack:` expresa directamente que hay historial y `stack[-1]` identifica la última página. El nombre `shared_printer` describe mejor la función de impresión. Separar la lectura de comandos de la lógica permite probarla sin teclado.

## Aplicación en backend

En una API que recibe trabajos de impresión, la cola conserva el orden de llegada. En una lista, `pop(0)` desplaza los elementos restantes y cuesta O(n). Para una cola local grande, `collections.deque` permite retirar con `popleft()` en O(1). Si los trabajos deben sobrevivir a un reinicio, hace falta almacenarlos de forma persistente.

## Ejecución

Desde la raíz del curso, con el entorno virtual activo, ejecutá

```bash
python Modulo_02_Fundamentos/Clase_10_Pilas_Y_Colas/Metreburns666.py
```

[Fundamentos](../README.md) · [Índice](../../README.md) · [Machete de Python](../../MACHETE_PYTHON.md)
