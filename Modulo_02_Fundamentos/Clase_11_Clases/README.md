# <img src="./cabecera-curso.svg" width="100%" alt="Clase 11 — Clases">

29/12/2026 · Fundamentos · Reto #08 · [MoureDev Campus](https://campus.mouredev.pro/courses/logica-programacion)

Clase completada · [Modelo de Brais Moure](Metreburns666.py) · Práctica independiente pendiente.

<img src="./descripcion-1.svg" width="100%" alt="Dos pilas, dos listas. Al agregar A a la primera pila, la segunda sigue vacía.">

## Consigna

Crear una clase con inicializador, atributos y un método que los muestre. Instanciarla, modificar los datos y volver a imprimirlos. El extra pide implementar una pila y una cola con operaciones para agregar, retirar, contar e imprimir.

## ¿Por qué el apellido cambia solo para Brais?

`Programmer` es la clase. `my_programmer` es una instancia. Al llamar a `my_programmer.print()`, Python pasa esa instancia como `self`. El método lee su estado actual.
1. El inicializador `__init__` guarda nombre, edad y lenguajes en la instancia. Al principio, el apellido se busca en la clase y vale `None`.
2. La asignación `my_programmer.surname = "Moure"` crea un atributo en esa instancia. Otra persona todavía lee `None` desde la clase.
3. Al cambiar la edad de 36 a 37, el apellido sigue siendo Moure. Las tres impresiones muestran el mismo objeto en momentos distintos.

## Extra · Dos formas de retirar datos

Cada inicializador crea una lista nueva. Si se agregan A, B y C, imprimir muestra el orden de salida sin vaciar la estructura.
- **Stack** usa `push()` y `pop()`. Imprime C, B, A con `reversed()`. Retira C y quedan dos elementos.
- **Queue** usa `enqueue()` y `dequeue()`. Imprime A, B, C. Retira A y quedan dos elementos.
En la demostración, la primera extracción de cada estructura se hace sin imprimir su retorno. Por eso, después del conteo 2, ambas muestran B. Al agotarse los datos, cada nueva extracción devuelve `None`.

## Pruebas del modelo

Se verificaron las 25 líneas de salida, los cambios de apellido y edad, el orden de extracción, el conteo, la impresión sin mutación, el vacío y la independencia entre instancias. También se probaron dos casos límite.
- Si se agrega `None`, retirarlo devuelve lo mismo que intentar retirar de una estructura vacía. El conteo previo permite distinguir ambos casos.
- `self.languages = languages` conserva la referencia. Si se agrega SQL a la lista original, también aparece en la instancia. Es el mismo fenómeno visto en la clase 08.

## Mejoras para practicar por separado

La línea 17 del original tiene 112 caracteres. Para respetar los 79 recomendados por PEP 8 se puede dividir la cadena en varias f-strings entre paréntesis. Los nombres de clases y métodos siguen las convenciones habituales. `mostrar_datos()` explicitaría qué imprime el método.
Si el apellido es opcional, `surname: str | None = None` describe mejor los valores admitidos. Si cada persona debe conservar una lista independiente, conviene copiarla al inicializar. Para importar las clases sin ejecutar la demostración, se puede usar la guarda `if __name__ == "__main__":`.

## Aplicación en backend

En un sistema de stock, dos pedidos pueden usar la misma clase y tener listas de productos distintas. Una prueba útil consiste en agregar un producto al primer pedido y comprobar que el segundo siga vacío. Para procesar pedidos en orden de llegada, `list.pop(0)` desplaza los restantes en O(n). En una cola local, `deque.popleft()` cuesta O(1).

## Ejecución

Desde la raíz del curso, con el entorno virtual activo, ejecutá

```bash
python Modulo_02_Fundamentos/Clase_11_Clases/Metreburns666.py
```

[Fundamentos](../README.md) · [Índice](../../README.md) · [Machete de Python](../../MACHETE_PYTHON.md)
