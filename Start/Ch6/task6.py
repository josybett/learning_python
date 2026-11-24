# Contar el tamaño en bytes de los archivos de texto en un directorio

# Hay un conjunto de archivos en el directorio "deps", que está al mismo nivel de directorio en el que se ejecuta tu código. No hay subdirectorios dentro de esta carpeta "deps".

# Tu tarea: Calcula y devuelve el tamaño total en bytes de los archivos de texto dentro del directorio "deps". Solo incluye en tu cálculo los archivos de texto que terminan con ".txt". Los demás archivos deben ignorarse.

# Parámetros

# No se pasan parámetros a tu función.

# Resultado

# int: Recuento total de bytes de todos los archivos de texto en el directorio

# ¿Quieres una pista?

# Consulta los módulos os y os.path en la biblioteca estándar de Python.

# Tu código deberá:

# Listar el contenido de la carpeta "deps".

# Iterar sobre cada archivo y determinar el tamaño de cada archivo si es un archivo "txt".

# Sumar el tamaño al recuento total de bytes si es un archivo de texto.

# Devolver el total de bytes

import os
from os import path

def count_text_files_size():
    folder = "deps"
    total_size = 0
    dirlist = os.listdir(folder)
    for file in dirlist:
        if file.endswith(".txt"):
            total_size += path.getsize(path.join(folder, file))
    return total_size

print(count_text_files_size())