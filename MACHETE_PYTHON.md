# Machete de Python y lógica de programación

## Preparación del entorno

Desde la raíz del repositorio:

```bash
source .venv/bin/activate
python --version
python -m pip --version
```

La activación ajusta el PATH de la terminal actual; no instala paquetes.

Sin activar el entorno:

```bash
.venv/bin/python --version
.venv/bin/python -m pip --version
```

Para desactivarlo:

```bash
deactivate
```

Las dependencias se instalarán en el entorno virtual cuando hagan falta.
El directorio .venv/ no se versiona.

## Referencia acumulativa

### Clase 03 — Variables y tipos

```python
# Un comentario por línea
lenguaje = "Python"
intentos = 1
precio = 1.5
activo = True
activo = False
print(f"¡Hola, {lenguaje}!")
print(activo, type(activo))  # False <class 'bool'>
```

- `=` vincula un nombre a un valor. Al reasignar, el nombre pasa a referirse al nuevo objeto.
- `type(x)` devuelve la clase exacta. `isinstance(x, T)` también acepta subclases.
- `int` representa enteros, `float` números de punto flotante, `bool` valores de verdad y `str` texto.
- `#` inicia un comentario. Las comillas triples delimitan cadenas. La primera instrucción de un módulo, clase o función puede ser una cadena de documentación.
- Usar `snake_case` para variables y `MAYUSCULAS_CON_GUIONES` para constantes por convención.
- Cuidado en formularios y APIs. `bool("False")` da `True` porque la cadena no está vacía.

[Repasar la clase 03](Modulo_02_Fundamentos/Clase_03_Sintaxis_Variables_Tipos_De_Datos_Y_Hola_Mundo/README.md)

### Clase 04 — Operadores y control

- `/` divide, `//` redondea el cociente hacia abajo y `%` devuelve el resto. Con enteros, `-7 // 3` da `-3`.
- `==` compara valores, `is` compara identidad e `in` comprueba pertenencia. Usá `is None` para detectar ausencia.
- `and` y `or` cortan la evaluación cuando conocen el resultado y devuelven un operando. `not` devuelve un booleano. `&` y `|` operan bit a bit sobre enteros.
- `if/elif/else` elige una rama. `for` recorre elementos. En un `while`, revisá qué cambia en cada vuelta.
- `range(inicio, fin)` excluye el fin. Probá límites, exclusiones y cantidad de resultados.
- Capturá el error esperado con `except ZeroDivisionError:`. Reservá `finally` para acciones que deban ejecutarse al salir.

[Repasar la clase 04](Modulo_02_Fundamentos/Clase_04_Operadores_Y_Estructuras_De_Control/README.md)

### Clase 05 — Funciones y alcance

- `print(x)` muestra el valor. `return x` termina la llamada y entrega el valor. Sin retorno explícito, la función devuelve `None`.
- `def f(a, b=0, *args, **kwargs):` declara un parámetro obligatorio, otro con valor predeterminado, una tupla de argumentos adicionales y un diccionario de argumentos por nombre.
- `return a, b` devuelve una tupla. `x, y = f()` requiere que el resultado se pueda desempaquetar en dos elementos.
- Para leer un nombre, revisá el ámbito local, las funciones envolventes, el módulo y los nombres incorporados, en ese orden.
- En una prueba, verificá por separado lo impreso y lo devuelto. El extra imprime 100 líneas y devuelve 53.

[Repasar la clase 05](Modulo_02_Fundamentos/Clase_05_Funciones_Y_Alcance/README.md)

## Clase 06 — Estructuras de datos
- `list.sort()` modifica la lista y devuelve `None`. `sorted(iterable)` crea una lista.
- Una tupla no admite reemplazos por índice. Un conjunto elimina duplicados y carece de orden garantizado.
- `dict` conserva el orden de inserción. Asignar una clave existente reemplaza el valor.
- Guardar teléfonos como texto preserva ceros iniciales. `isdigit()` acepta ². Para limitarse a 0–9, combinar la comprobación de dígitos con `isascii()`.

[Repasar la clase 06](Modulo_02_Fundamentos/Clase_06_Estructuras_De_Datos/README.md)

## Clase 07 — Cadenas de caracteres

`texto[i:j]` excluye j. `find()` devuelve -1 si no encuentra el texto. `split()` separa y `join()` une. `strip()` recorta los extremos. Guardá el resultado de cada transformación porque `str` es inmutable.

En el modelo, `aabb` es isograma por tener frecuencias iguales. Validá la entrada vacía antes de consultar la primera frecuencia.

[Repasar la clase 07](Modulo_02_Fundamentos/Clase_07_Cadenas_De_Caracteres/README.md)

## Clase 08 — Valor y referencia

- Reasignar un parámetro cambia el vínculo local. Modificar una lista compartida afecta a quienes la usan.
- `==` compara valores e `is` comprueba identidad. Dos listas distintas pueden tener el mismo contenido.
- `b = a` comparte el objeto. Si `a` es una lista, `a.copy()` crea otra lista que comparte los elementos internos.
- Para ordenar sin cambiar la lista original, usar `sorted(datos)`.

[Repasar la clase 08](Modulo_02_Fundamentos/Clase_08_Valor_Y_Referencia/README.md)

## Clase 09 — Recursividad

- El caso base termina una rama. Cada llamada debe acercarse a él.
- Imprimir antes de llamar muestra la bajada. Multiplicar por el valor devuelto espera la vuelta.
- Con índices desde cero, F(0) = 0 y F(7) = 13. Si el primer término ocupa la posición 1, el 13 está en la posición 8.
- Una rama sin retorno explícito devuelve `None`. La anotación `-> int` no lo impide.
- La memoización reutiliza resultados. Una pila explícita permite recorrer árboles profundos.

[Repasar la clase 09](Modulo_02_Fundamentos/Clase_09_Recursividad/README.md)

## Clase 10 — Pilas y colas

- Pila LIFO. Con A, B y C, `pop()` devuelve C. Para mirar el último elemento sin retirarlo, usá `pila[-1]`.
- Cola FIFO. Con A, B y C, `pop(0)` devuelve A. En una lista cuesta O(n). Con `deque`, `popleft()` cuesta O(1).
- Antes de consultar o retirar, comprobá que haya elementos con `if pila:` o `if cola:`.
- Si al volver de B a A se descarta B, el navegador pierde la posibilidad de avanzar. En el modelo de Brais, `adelante` queda pendiente.

[Repasar la clase 10](Modulo_02_Fundamentos/Clase_10_Pilas_Y_Colas/README.md)

## Clase 11 — Clases

- `self` identifica la instancia que recibe la llamada. `__init__` establece su estado inicial.
- `obj.surname = "Moure"` crea un atributo en el objeto. En el modelo, `Programmer.surname` sigue valiendo `None`.
- `self.stack = []` dentro del inicializador crea una lista por pila. Asignar una lista recibida como argumento conserva la referencia.
- `count()` devuelve la cantidad. `print()` recorre sin eliminar. Si entran A, B y C, la pila retira C y la cola retira A.
- Si se admite `None` como dato, el retorno por sí solo no indica si la estructura estaba vacía.

[Repasar la clase 11](Modulo_02_Fundamentos/Clase_11_Clases/README.md)
