# LinkedIn Learning Python course by Joe Marini
# Example file for complex types

# Sequences: Lists and Tuples
# These are -- surprise -- sequences of values
mylist = [0, 1, "two", 3.2, False]
print(len(mylist))

# to access a member of a sequence type, use []
print(mylist[2])
print(mylist[-1]) # muestra el último
mylist[0] = 10
print(mylist)

# add a list to another list
another_list = [6,7,8]
mylist = mylist + another_list
print(mylist)

# a un string se puede acceder como una cadena pero no se puede cambiar un valor indexado 
mystr = "This is a string"
print(mystr[3])
# mystr[0] = "t" # this will cause an error

# use slices to get parts of a sequence
print(mylist[1:4:2])
print(mylist[:4:2])
print(mylist[::2])
print(mylist[:-1:3])
print(mylist[:-1:4])

# you can use slices to reverse a sequence
print(mylist[::-1]) # reordena de reversa

# Tuples are like lists, but they are immutable
#Las tuplas son  INMUTABLES, se declara con paréntesis en ugar de corchetes
mytuple = (0,1,2,"six")
print(mytuple[1])
# mytuple[0] = 10 # this will cause an error

# Sets are also sequences, but they contain unique values
# Los conjuntos son con llaves {} y no permiten duplicados, filtra autimaticamnete
myset = {1,2,3,2,4,"hola"}
print(myset)

# Set, however, can not be indexed like lists or tuples
# print(myset[0]) # this will cause an error

# Test for membership
print(1 in mylist)
print(3 in mytuple)
print(5 in myset)
