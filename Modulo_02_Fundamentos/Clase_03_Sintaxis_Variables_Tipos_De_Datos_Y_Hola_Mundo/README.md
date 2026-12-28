# <img src="./cabecera-curso.svg" width="100%" alt="Clase 03 — Sintaxis, variables, tipos de datos y Hola Mundo">

**17/12/2026 · Fundamentos · Reto #00 · Python 3.14.4 · Completada**

[Enunciado del reto #00](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/00%20-%20SINTAXIS%2C%20VARIABLES%2C%20TIPOS%20DE%20DATOS%20Y%20HOLA%20MUNDO/ejercicio.md) · [Roadmap](https://retosdeprogramacion.com/roadmap)

<a name="qué-cambia-al-reasignar-una-variable"></a>
<img src="./descripcion-1.svg" width="100%" alt="¿Qué cambia al reasignar una variable? · En Python un nombre se vincula a un objeto. La asignación evalúa la expresión de la derecha y vincula el resultado al nombre de la izquierda. El tipo pertenece al objeto. En el ejercicio, my_variable queda asociado a la segunda cadena.">

<!-- Fuente de la tarjeta
## ¿Qué cambia al reasignar una variable?

En Python un nombre se vincula a un objeto. La asignación evalúa la expresión de la derecha y vincula el resultado al nombre de la izquierda. El tipo pertenece al objeto. En el ejercicio, `my_variable` queda asociado a la segunda cadena.
-->

```python
my_bool = True
my_bool = False
print(my_bool)        # False
print(type(my_bool))  # <class 'bool'>
```

La segunda asignación cambia el valor que recuperamos. Las dos expresiones son booleanas, así que mirar solo el tipo no permite saber cuál quedó guardada. Para mostrar ambos estados se puede imprimir el valor antes y después de la reasignación.

## Comentarios, cadenas y documentación

El signo `#` fuera de una cadena inicia un comentario hasta el final de la línea. El encabezado del ejercicio ya muestra cómo comentar varias líneas consecutivas. Las comillas triples, simples o dobles, delimitan cadenas que pueden abarcar varias líneas.

```python
# Este comentario ocupa
# dos líneas del archivo.

def saludo():
    """Devuelve el saludo del ejercicio."""
    return "¡Hola, Python!"
```

La cadena al comienzo de la función es su *docstring*. Se puede consultar con `saludo.__doc__`. También puede haber una al principio de una clase o un módulo. En el archivo original, los comentarios y las líneas vacías previas no cuentan como instrucciones. Por eso el primer bloque con comillas triples es el *docstring* del módulo. Los bloques posteriores son expresiones de cadena sin asignar. Ninguno imprime texto por sí solo.

## Constantes y estilo

`my_variable` sigue la convención snake_case. `MY_CONSTANT` indica que se espera mantener ese valor. Python permite reasignarlo. La anotación opcional `Final` ayuda al verificador de tipos a advertir sobre una reasignación.

```python
from typing import Final

MAX_INTENTOS: Final[int] = 3
```

Para mejorar la legibilidad según PEP 8, escribir `# Ingresamos` con un espacio y separar un comentario en línea del código con al menos dos espacios. La solución original se conserva con sus decisiones de estilo.

## Tipos y ejecución

La consigna usa «primitivos» en sentido didáctico. En Python los valores son objetos. El ejercicio cubre los cuatro tipos básicos del ejemplo del profesor. También existen otros tipos incorporados, como `complex` para números complejos.

Desde el directorio de la clase, con el entorno del curso activo en Warp, se ejecutó `python Metreburns666.py`. La salida observada fue la siguiente.

```text
¡Hola, Python!
<class 'int'>
<class 'float'>
<class 'bool'>
<class 'str'>
<class 'str'>
```

- `1` es un entero y `1.5` es un número de punto flotante.
- `True` y `False` representan valores de verdad.
- Las dos últimas líneas coinciden porque tanto las comillas simples como las dobles producen cadenas. La solución propia comprueba ambas con `type()`. El archivo de MoureDev comprueba una de ellas.

## Aplicación en backend

Una API puede recibir un booleano JSON o texto enviado por un formulario. La cadena `"False"` tiene contenido, por lo que convertirla directamente con `bool()` produce `True`. Un campo booleano de un serializador permite validar la entrada antes de usarla.

```python
assert bool("False") is True
assert bool(False) is False
assert isinstance(True, int)
assert type(True) is bool
```

Para una entrevista, conviene explicar por qué pasan las dos últimas comprobaciones. `bool` hereda de `int`. `isinstance` reconoce esa relación y `type` devuelve la clase exacta.

## Contribución a la comunidad

[PR #9952 — #00 - Python](https://github.com/mouredev/roadmap-retos-programacion/pull/9952) · [Commit f5a89d768](https://github.com/Metreburns666/roadmap-retos-programacion/commit/f5a89d768908441d8ebf7892f78ab499cbcfb84b) · Abierta al verificar el 17/12/2026.

La rama `reto-00-python` del fork contiene una versión revisada con comentarios de bloque escritos con `#`. La PR agrega un archivo de 30 líneas. Su aceptación es independiente de la finalización del ejercicio. No hubo evaluación en esta clase.

[Solución original](Metreburns666.py) · [Fundamentos](../README.md) · [Machete](../../MACHETE_PYTHON.md)
