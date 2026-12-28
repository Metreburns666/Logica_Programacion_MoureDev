# <img src="./cabecera-curso.svg" width="100%" alt="Clase 06 — Estructuras de datos">

18/12/2026 · Fundamentos · [Reto #03](https://github.com/mouredev/roadmap-retos-programacion/blob/main/Roadmap/03%20-%20ESTRUCTURAS%20DE%20DATOS/ejercicio.md)

Clase completada. El [modelo en Python](Metreburns666.py) es de Brais Moure (MoureDev). Se conserva con atribución. Práctica independiente pendiente, sin PR del modelo.

<a name="parte-obligatoria"></a>
<img src="./descripcion-1.svg" width="100%" alt="Parte obligatoria · La elección depende de cómo se consulta la información, si el orden importa y qué se puede repetir.">

<!-- Fuente de la tarjeta
## Parte obligatoria

La elección depende de cómo se consulta la información, si el orden importa y qué se puede repetir.
-->

| Colección | Qué muestra el ejemplo | Cuándo elegirla |
| --- | --- | --- |
| Lista | Agrega dos veces Castor, borra por valor, reemplaza por índice y ordena en el lugar. | Una secuencia editable con duplicados. |
| Tupla | Accede por posición y crea otra tupla al ordenar. | Un grupo fijo de valores, como un par de coordenadas. |
| Conjunto | Agregar dos veces el mismo correo deja una sola entrada. Permite eliminar elementos. | Pertenencia o valores únicos. |
| Diccionario | Agrega un correo, borra el apellido, actualiza la edad y reconstruye por clave. | Buscar un valor por una clave única. |

Ordenar y guardar el orden son decisiones distintas. `sorted(my_set)` devuelve una lista ordenada. Al convertirla otra vez en conjunto se pierde la garantía de orden. Un diccionario sí conserva el orden de inserción, aunque agregar claves nuevas no mantiene automáticamente el orden alfabético.

## Extra · Agenda por terminal

El menú pide primero la operación y después los datos. Permite buscar, insertar, actualizar, eliminar y salir. La función interna lee el nombre del ámbito exterior y modifica el diccionario compartido. El teléfono se guarda como texto, por lo que conserva el cero inicial. La agenda dura una sesión.

## Pruebas y límites observados

- Alta con 01234567890, búsqueda, cambio a 8, nueva búsqueda y baja correctos. Las operaciones sobre un contacto ausente y la opción inválida muestran avisos.
- Un teléfono vacío, con letras, espacios, signo o 12 dígitos se rechaza. Al fallar una actualización se conserva el valor previo.
- El modelo admite un nombre vacío. Repetir un alta con la misma clave sobrescribe el número. `isdigit()` acepta incluso ².

## Mejoras para una práctica propia

Definir qué hacer con homónimos y nombres en blanco. Si se exigen dígitos del 0 al 9, especificarlo al validar. Separar el menú de las operaciones para poder probarlas sin simular una terminal. Para mejorar la lectura, pasar el nombre explícitamente, corregir «a a eliminar» y dividir las líneas 73 y 91 del original, que superan las 79 columnas recomendadas por PEP 8.

En una API con Django REST Framework, dos personas llamadas Ana deberían poder coexistir. Un identificador estable distingue los registros, el serializer valida el teléfono como texto y la base de datos conserva los contactos entre solicitudes. Una prueba útil comprueba que una actualización inválida deja intacto el número anterior.

[Fundamentos](../README.md) · [Índice](../../README.md) · [Machete](../../MACHETE_PYTHON.md)
