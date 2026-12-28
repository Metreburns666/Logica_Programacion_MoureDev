# /*
#  * EJERCICIO:
#  * Muestra ejemplos de todas las operaciones que puedes realizar con cadenas de caracteres
#  * en tu lenguaje. Algunas de esas operaciones podrían ser (busca todas las que puedas):
#  * - Acceso a caracteres específicos, subcadenas, longitud, concatenación, repetición,
#  *   recorrido, conversión a mayúsculas y minúsculas, reemplazo, división, unión,
#  *   interpolación, verificación...



"""
Operaciones
"""

s1 = "Hola"
s2 = "Python"

# Concatenación
print(s1 + ", "  + s2 + "!")

# Repetición
print((s1 + ", " + s2 + "!. ")*3)

# Indexación
print(s1[0] + s1[1] + s1[2] + s1[3])

# Lo mismo, pero con salto de linea
print(s1[0] + "\n" + s1[1] + "\n" + s1[2] + "\n" + s1[3])

# Longitud
print(len(s2))

# Slicing (porción)
#   Aca le estamos indicando un desde/hasta que elemento
print(s2[2:6])

#   Aca si queremos que vaya desde un elemento "X" hasta el final
print(s2[2:])

#   Aca si queremos que vaya desde el principio hasta un elemento "X"
print(s2[:2])

# Búsqueda
print("Hola" in s1)
print("Hola" in s2)
print("H" in s1)
print("H" in s2)
print("y" in s1)
print("y" in s2)
print("Pyth" in s2)

# Reemplazo
print(s1.replace("o","a"))

# Division
print(s2.split("th"))

# Mayúsculas y minúsculas y primera letra en mayúsculas
print(s2.upper())
print(s2.lower())
print("lucas metrebian".title())
print("lucas metrebian".capitalize())

# Eliminación de espacios al principio y al final
print(" lucas metrebian ".strip() + "@dev.com")

# Búsqueda al principio y al final
print(s1.startswith("Ho"))
print(s1.startswith("Py"))
print(s1.endswith("la"))
print(s2.endswith("thon"))

# Búsqueda de posición
print("Lucas Metrebian @dev.com".find("Lucas"))
print("Lucas Metrebian @dev.com".find("dev"))
print("Lucas Metrebian @dev.com".find("M"))
print("Lucas Metrebian @dev.com".find("m"))
print("Lucas Metrebian @dev.com".lower().find("m"))

s3 = "Lucas Metrebian @dev.com"

# Búsqueda de ocurrencias
print(s3.lower().count("m"))

# Formateo
print("Saludo: {}, Lenguaje: {}!".format(s1,s2))

# Interpolación
print(f"Saludo: {s1}, Lenguaje: {s2}!")

# Transformación de lista de caracteres
print(list(s3))

# Transformación de lista en cadena
l1 = [ s1, ", ", s2,"!"]
print("".join(l1))

# Transformaciones numéricas
s4 = "123456"
print(s4)
print(type(s4))
s4 = int(s4)
print(s4)
print(type(s4))

s5 = "123456.123"
print(s5)
print(type(s5))
s5 = float(s5)
print(s5)
print(type(s5))

# Comprobaciones varias para cadenas de texto
print(s1.isalnum())
print(s1.isalpha())
print(s1.isnumeric())

"""
Extra
  DIFICULTAD EXTRA (opcional):
  Crea un programa que analice dos palabras diferentes y realice comprobaciones
  para descubrir si son:
  - Palíndromos
  - Anagramas
  - Isogramas
"""

def check(word1: str, word2: str):

    # Palíndromos
    print(f"¿{word1} es un palíndromo?: {word1 == word1[::-1]}")
    print(f"¿{word2} es un palíndromo?: {word2 == word2[::-1]}")

    # Anagramas
    print(f"¿{word1} es anagrama de {word2}?: {sorted(word1) == sorted(word2)}")

    # Isogramas

    def isogram(word: str) -> bool:

        word_dict = dict()
        for character in word:
            word_dict[character] = word_dict.get(character, 0) + 1

        isogram = True
        values = list(word_dict.values())
        isogram_len = values[0]
        for word_count in values:
            if word_count != isogram_len:
                isogram = False
                break

        return isogram

    print(f"¿{word1} es un isograma?: {isogram(word1)}")
    print(f"¿{word2} es un isograma?: {isogram(word2)}")


check("radar", "pythonpythonpythonpython")
# check("amor", "roma")
