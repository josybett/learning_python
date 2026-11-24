# Encuentra la cadena más larga en una lista de cadenas

# Se te da una lista de cadenas.

# Tu tarea: Devuelve la longitud de la cadena más larga de la lista.

# Parámetros

# the_strings: Una lista de cadenas

# Resultado

# int: La longitud de la cadena más larga de la lista

# Ejemplo 1:

# Entrada: ["Hola", "Mundo", "Esto es una cadena"]

# Resultado: 16

# ¿Quieres una pista?

# Tendrás que examinar cada cadena de la lista.

# Tendrás que calcular la longitud de cada cadena.

# Tendrás que devolver la longitud de la cadena más larga

# Python code​​​​​​‌‌‌‌‌​​‌‌‌​‌​‌​​‌‌‌‌​‌‌‌​ below
# Use print("messages...") to debug your solution.

show_expected_result = False
show_hints = False

def find_largest(list):
    num = []
    for i in list:
        num.append(len(i))
    return max(num)

test_strings = [
    "Hello World!",
    "And how can this be? For he is the Kwisatz Haderach!",
    "Four score and seven years ago",
    "Life moves pretty fast. If you don’t stop and look around once in a while, you could miss it."
]
result = find_largest(test_strings)
print(result)