# Write a Python program to get next day of a given date.

# Sample Output

# Input a year: 1974
# Input a month [1-12]: 2
# Input a day [1-31]: 15
# The next date is [yyyy-mm-dd] 1974-2-16.

#Solution
year = int(input("Enter Year: "))
month = int(input("Enter Month: "))
day = int(input("Enter Day: "))
    
if (year % 4 == 0):
  leap_year = True
elif (year % 4 != 0):
  leap_year = False
else:
  leap_year = False


if month in (1, 3, 5, 7, 8, 10, 12):
  month_length = 31
elif month == 2:
  if leap_year:
    month_length = 29
  else:
    month_length = 28
else:
  month_length = 30

if day < month_length:
  day += 1
else:
  day = 1
  if month == 12:
    month = 1
    year += 1
  else:
    month += 1
print ("The next date is [yyyy-mm-dd] %d-%d-%d." % (year, month, day))