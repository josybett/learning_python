# Python code​​​​​​‌‌‌‌‌​​​​​​‌‌​‌​‌‌‌​​​​‌​ below
# Use print("messages...") to debug your solution.

show_expected_result = True
show_hints = False

def count_numbers(which, numbers):
    if which == "even":
        return calEven(numbers)
    elif which == "odd":
        return calOdd(numbers)
    else:
        print("Valor incorrecto se permite solo 'even' o 'odd'")
    return -1

def calEven(numbers):
    res = []
    for n in numbers:
        if n % 2 == 0:
            res.append(n)
    return len(res)

def calOdd(numbers):
    res = []
    for n in numbers:
        if n % 2 != 0:
            res.append(n)
    return len(res)