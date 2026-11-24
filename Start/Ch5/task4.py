# Cuenta el número de instancias de un día de la semana en particular en un mes/año determinado.

# Se te proporciona un mes y un año, junto con un día de la semana (de lunes a domingo).

# Tu tarea: Devuelve el número de instancias de ese día de la semana en el mes dado.

# Parámetros

# año: Año de cuatro dígitos

# mes: Mes de dos dígitos

# quédía: Número del día de la semana (0 es lunes, 6 es domingo)

# Resultado

# entero: El número de veces que ocurre el día de la semana dado dentro del mes especificado.

# Restricciones

# Los valores de año y mes siempre son valores de calendario válidos.

# El argumento quédía siempre es de 0 a 6, ambos inclusive.

# Ejemplo 1:

# Entrada: 2025, 12, 0 (diciembre de 2025, lunes)

# Resultado: 5 (Hay cinco lunes en diciembre de 2025).

# Ejemplo 2:

# Entrada: 2030, 1, 5 (enero de 2030, sábado)

# Resultado: 4 (Hay cuatro sábados en enero de 2030).

# ¿Quieres una pista?

# Echa un vistazo a la clase calendar en la documentación de Python. La clase monthcalendar te será útil


import calendar

def count_weekday(year, month, weekday):
    cal = calendar.monthcalendar(year, month)
    return sum(1 for week in cal if week[weekday] != 0)

print(count_weekday(2025, 12, 0))
print(count_weekday(2030, 1, 5))

def count_weekday_v2(theyear, themonth, whichweekday):
    daycount = 0
    cal = calendar.monthcalendar(theyear, themonth)
    for week in cal:
        if week[whichweekday] != 0:
            daycount += 1
    return daycount

print(count_weekday_v2(2025, 12, 0))
print(count_weekday_v2(2030, 1, 5))