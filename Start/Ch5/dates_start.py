#
# Example file for working with date information
# LinkedIn Learning Python course by Joe Marini
#


from datetime import date
from datetime import datetime

## DATE OBJECTS
# Get today's date from the simple today() method from the date class
today = date.today()
print("Today's date:", today)

# print out the date's individual components
print("Date components:", today.day, today.month, today.year)

# retrieve today's weekday (0=Monday, 6=Sunday)
print("Today's weekday number:", today.weekday())
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
print("Today's weekday name:", days[today.weekday()])


## DATETIME OBJECTS
# Get today's date from the datetime class
today = datetime.now()
print("The current date and time is:", today)

# Get the current time
t = datetime.time(datetime.now())
print("The current time is:", t)