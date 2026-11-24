#
# Example file for working with os.path module
# LinkedIn Learning Python course by Joe Marini
#

import os
from os import path

# Print the name of the OS
print(os.name)

# Check for item existence and type
print("Item exists:", path.exists("textfile.txt"))
print("Item is a file:", path.isfile("textfile.txt"))
print("Item is a directory:", path.isdir("textfile.txt"))

# Work with file paths
print("Item path:", path.realpath("textfile.txt"))
print("Item path and name:", path.split(path.realpath("textfile.txt")))

# Get the modification time
import time
t = time.ctime(path.getmtime("textfile.txt"))
print(t)

# Calculate how long ago the item was modified
import datetime
print("Modification time:", datetime.datetime.fromtimestamp(path.getmtime("textfile.txt")))
td = datetime.datetime.now() - datetime.datetime.fromtimestamp(path.getmtime("textfile.txt"))
print("It has been " + str(td) + " since the file was modified")
print("Or, " + str(td.total_seconds()) + " seconds")
