#  * EJERCICIO:
#  1 - Crea un comentario en el código y coloca la URL del sitio web oficial del
#      lenguaje de programación que has seleccionado.
#  2 - Representa las diferentes sintaxis que existen de crear comentarios
#      en el lenguaje (en una línea, varias...).
#  3 - Crea una variable (y una constante si el lenguaje lo soporta).
#  4 - Crea variables representando todos los tipos de datos primitivos
#      del lenguaje (cadenas de texto, enteros, booleanos...).
#  5 - Imprime por terminal el texto: "¡Hola, [y el nombre de tu lenguaje]!"




# Ejercicio #1

# https://python.org

# Ejercicio #2

# Comentario en una linea

"""

Esto también es
un comentario
en varias lineas

"""
'''
Esto también es
otra forma de
hacer un comentario
en varias lineas

'''

# Ejercicio #3

# A continuation definimos una variable en formato snake_case

my_variable = "Mi variable"

# Redefinimos la variable
my_variable = "Nuevo valor de mi variable"

"""
A continuación
definimos una constante en python
aunque esta misma se pueda modificar,
de esta forma lo que hacemos, es por convención
indicar de que queremos que se respete esta variable
de la forma que esta

"""

MY_CONSTANT = "Mi constante" # por convención

# Ejercicio #4

#Ingresamos los distintos tipos de datos primitivos
my_int = 1
my_float = 1.5
my_bool = True
my_bool = False
my_string = "MI cadena de texto"
my_other_string = 'Mi otra cadena de texto'

# Ejercicio #5
print("¡Hola, Python!")


# Verificamos a traves de la función "type" el tipo de dato de cada variable
print(type(my_int))
print(type(my_float))
print(type(my_bool))
print(type(my_string))
print(type(my_other_string))
