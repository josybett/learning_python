#
# Example file for working with timedelta objects
# LinkedIn Learning Python course by Joe Marini
#


from datetime import date
from datetime import datetime
from datetime import timedelta

# construct a basic timedelta and print it
print(timedelta(days=365, hours=5, minutes=1))

# print today's date
now = datetime.now()
print("Today is: ", now)

# print today's date one year from now
print("One year from now it will be: ", str(now + timedelta(days=365)))

# create a timedelta that uses more than one argument
print("In 2 days and 3 weeks, it will be: " + str(now + timedelta(days=2, weeks=3)))

# calculate the date 1 week ago, formatted as a string
t = datetime.now() - timedelta(weeks=1)
s =  t.strftime("%A %B %d, %Y")
print("One week ago it was: ", s)


### How many days until April Fools' Day?
today = date.today()
april_fools_day = date(today.year, 4, 1)
if april_fools_day < today:
    april_fools_day = april_fools_day.replace(year=today.year + 1)
print("April Fools' Day is in", (april_fools_day - today).days, "days")