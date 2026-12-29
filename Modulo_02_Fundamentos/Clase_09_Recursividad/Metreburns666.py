# /*
#  * EJERCICIO:
#  * Entiende el concepto de recursividad creando una función recursiva que imprima
#  * números del 100 al 0.
#  *
#  * DIFICULTAD EXTRA (opcional):
#  * Utiliza el concepto de recursividad para:
#  * - Calcular el factorial de un número concreto (la función recibe ese número).
#  * - Calcular el valor de un elemento concreto (según su posición) en la
#  *   sucesión de Fibonacci (la función recibe la posición).
#  */


"""
Ejercicio:
Cuenta regresiva
de 100 a 0
"""

def cuenta_regresiva(numero: int):
    if numero >= 0:
        print(numero)

        cuenta_regresiva(numero - 1)


cuenta_regresiva(100)

"""
Ejercicio Extra
Numero #1
Calcular el factorial de un numero
"""

def factorial(numero: int) -> int:
    if numero < 0:
        print("Los números negativos no son validos")
        return 0
    elif numero == 0:
        #print("El factorial de cero es 1")
        return 1
    else:
        return numero * factorial(numero - 1)

factor = (factorial(5))
print(factor)

"""
Ejercicio Extra
Numero #2
Sucesión de Fibonacci
Calcular el valor según su posición
"""


def poss_fibonacci(num_poss: int) -> int:

    if num_poss < 0:
        print("El numero ingresado debe ser positivo")
    elif num_poss == 0:
        return 0
    elif num_poss == 1:
        return 1
    else:
        return poss_fibonacci(num_poss - 1) + poss_fibonacci (num_poss - 2)


print(poss_fibonacci(7))