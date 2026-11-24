# Determinar si una cadena es un palíndromo

# A tu función se le da una cadena como parámetro.

# Tu tarea: Devolver un valor booleano Verdadero o Falso, que indique si la cadena es un palíndromo. Un palíndromo es una cadena que se lee igual de adelante hacia atrás que de atrás hacia adelante, ignorando espacios, mayúsculas y puntuación.

# Ejemplos de palíndromos: "Radar", "¡Coche de carreras!" y "Señora, soy Adam."

# "Radar" es igual de adelante hacia atrás que de atrás hacia adelante, ignorando las mayúsculas y minúsculas.

# "¡Coche de carreras!" también es igual en ambos sentidos, ignorando mayúsculas y minúsculas y puntuación, y eliminando el espacio.

# "Señora, soy Adam" es igual cuando se eliminan toda la puntuación, los espacios y las mayúsculas y minúsculas.

# Parámetros

# teststr: Una cadena

# Resultado

# Booleano: Verdadero o Falso dependiendo de si la cadena es un palíndromo

# Restricciones

# El parámetro teststr siempre tiene al menos un carácter de longitud.

# Ejemplo 1:

# Entrada: "¡Hola Mundo!"

# Resultado: Falso

# Ejemplo 2:

# Entrada: "Radar"

# Resultado: Verdadero
import re

def is_palindrome(teststr):
  val = False
  texto_limpio = re.sub(r'[^\w\s]', '', teststr)
  teststr = texto_limpio.casefold().replace(" ", "")
  reversedstr = teststr[::-1]
  print(teststr)
  print(reversedstr)
  if teststr == reversedstr:
    val = True
  return val

print(is_palindrome("Radar,  '"))