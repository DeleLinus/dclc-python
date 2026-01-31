# Source: https://pynative.com/python-date-and-time-exercise/
import datetime
#################################################################
# Exercise 1: Print Current Date and Time
current_date_time = datetime.datetime.now()
print(f"Current Date and Time: {current_date_time}")
#################################################################
# Exercise 2: Convert String Into Datetime Object
date_string = "Feb 25 2020 4:20PM"
datetime_object = datetime.datetime.strptime(date_string, '%b %d %Y %I:%M%p')
print(datetime_object)
#################################################################
# Exercise 3: Subtract a Week From a Given Date
# Write a code to subtract a week (7 days) from a given date.
given_date = datetime.datetime(2020, 2, 25)
res_date = given_date - datetime.timedelta(weeks=1)
print(res_date.date())

#################################################################
# Exercise 4: Format DateTime
# Write a code to print date in the following format (Day_name  Day_number  Month_name  Year)
given_date = datetime.datetime(2020, 2, 25)
res_date = datetime.datetime.strftime(given_date, '%A %d %B %Y')
print(res_date)

#################################################################
# Exercise 5: Find Day of Week
# Write a code to find the day of the week of a given date.
given_date = datetime.datetime(2020, 7, 26)
given_dow = given_date.strftime("%A")
print(given_dow)

#################################################################
# Exercise 6: Add Week to Given Date
given_date = datetime.datetime(2020, 3, 22, 10, 0, 0)
new_date = given_date + datetime.timedelta(days=7, hours=12)
print(new_date)

#################################################################
# Exercise 7: Print Current Time in Milliseconds
import time

now_in_ms = int(round(time.time() * 1000))
print(now_in_ms)
now_in_ms =  int(round(datetime.datetime.now().timestamp() *1000))
print(now_in_ms)

#################################################################
# Exercise 8: Convert Datetime into String
given_date = datetime.datetime(2020, 2, 25)
given_date_str = given_date.strftime("%Y-%m-%d %H:%M:%S")
print(given_date_str)

#################################################################
# Exercise 9: Calculate the date 4 months from the current date
given_date = datetime.datetime(2020, 2, 25).date()
from dateutil.relativedelta import relativedelta
four_months_time = given_date + relativedelta(months=4)
print(four_months_time)
#################################################################
# Exercise 10: Calculate Days Between Two Dates
# 2020-02-25
date_1 = datetime.datetime(2020, 2, 25)

# 2020-09-17
date_2 = datetime.datetime(2020, 9, 17)

delta = None
if date_1 > date_2:
    print("date_1 is greater")
    delta = date_1 - date_2
else:
    print("date_2 is greater")
    delta = date_2 - date_1
print("Difference is", delta.days, "days")
