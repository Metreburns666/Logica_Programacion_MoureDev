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
