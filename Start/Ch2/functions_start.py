# LinkedIn Learning Python course by Joe Marini
# Example file for working with functions


# define a basic function
# def hello(greeting):
#     print("hello world!")
#     name = input("What is your name? ")
#     print(greeting, name)

# hello("hi")

# function that takes parameters
# def cube(x):
#     return x * x * x

# print(cube(3))
# result = cube(4)
# print(result)

# function that returns a value


# function with default value for an parameter
# def hello(greeting, name=None):
#     print("hello world!")
#     if name == None:
#         name = input("What is your name? ")
#     print(greeting, name)

# hello(name="John", greeting="Nice to meet you")

# function with variable number of parameters
def multi_add(start, *args):
    result = start
    for x in args:
        result += x
    return result

print(multi_add(0, 2, 3, 4, 5))
