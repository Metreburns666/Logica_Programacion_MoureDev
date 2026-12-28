# <img src="./cabecera-curso.svg" width="100%" alt="Clase 05 — Funciones y alcance">

**18/12/2026 · Fundamentos · Python** · [Enunciado oficial](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/02%20-%20FUNCIONES%20Y%20ALCANCE/ejercicio.md)

Clase completada con el modelo de Brais Moure (MoureDev). Lucas Metrebian adaptó el saludo inicial. Práctica independiente pendiente.

[Archivo de referencia](Metreburns666.py)

<a name="imprimir-y-devolver-un-valor"></a>
<img src="./descripcion-1.svg" width="100%" alt="Imprimir y devolver un valor · Una función puede mostrar un mensaje y terminar sin un retorno explícito. En ese caso devuelve None. Con return, quien llama recibe un valor que puede guardar, comparar o transformar. En el ejemplo de la clase, saludo() escribe en consola y return_greet() entrega una cadena.">

<!-- Fuente de la tarjeta
## Imprimir y devolver un valor

Una función puede mostrar un mensaje y terminar sin un retorno explícito. En ese caso devuelve `None`. Con `return`, quien llama recibe un valor que puede guardar, comparar o transformar. En el ejemplo de la clase, `saludo()` escribe en consola y `return_greet()` entrega una cadena.
-->

## Parámetros y argumentos

El parámetro es el nombre declarado en la función. El argumento es el valor que se pasa al llamarla. Se puede indicar por posición o por nombre. Un valor predeterminado se usa cuando se omite el argumento.

- `*args` reúne argumentos posicionales adicionales en una tupla. `**kwargs` reúne los argumentos por nombre adicionales en un diccionario.
- `return "Hola", "Python"` devuelve una sola tupla. Al asignarla a dos nombres, Python desempaqueta sus elementos.
- `len` y `type` son funciones incorporadas. `upper` es un método de las cadenas.

## Alcance de los nombres

Al leer un nombre, Python busca primero en el ámbito local, después en las funciones envolventes, luego en el módulo y finalmente entre los nombres incorporados. En `hello_python()`, la variable local existe durante la llamada y la global se lee desde el módulo. Una función interna puede acceder a nombres de la función que la contiene.

## Aplicación en backend

En un sistema de stock, la misma regla puede servir para una API y para un reporte. La función devuelve la cantidad disponible y cada consumidor decide cómo mostrarla.

```python
def stock_disponible(total: int, reservado: int = 0) -> int:
    return total - reservado


assert stock_disponible(12, reservado=5) == 7
assert stock_disponible(12) == 12
assert stock_disponible(4, 4) == 0
```

El ejemplo supone cantidades válidas. Si se admiten reservas por encima del stock, hace falta definir qué significa un resultado negativo.

## Reto #02 y extra

El modelo recorre del 1 al 100 inclusive. Sustituye 27 múltiplos exclusivos de 3, 14 exclusivos de 5 y 6 comunes. Quedan **53 números**. La función imprime 100 líneas y devuelve 53. La llamada externa imprime ese retorno en una línea adicional.

Se comprobó cada posición con las cadenas del ejemplo y con cuatro pares adicionales, incluidos textos vacíos, Unicode y valores iguales. El archivo completo produce 125 líneas.

[Volver a Fundamentos](../README.md) · [Machete](../../MACHETE_PYTHON.md)
