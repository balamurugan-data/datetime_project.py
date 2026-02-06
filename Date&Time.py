

import datetime

year = int(input("Enter year: "))
month = int(input("Enter month (1-12): "))
day = int(input("Enter date (day): ")) # Monday,Tuesday,.......

d = datetime.date(year,month,day)

print("Date:", d)
print("Day:",d.strftime("%a"))  # %b -- Off Name 
print("Day:",d.strftime("%A")) # %B -- Full Name at Any latters


