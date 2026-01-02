from datetime import date
x=date.today()
print(x.day)
print(x.year)
print(x.month)



today = date.today()
dob = input("Enter your birth date (dd/mm/yyyy): ")
day, month, year = dob.split('/')
birth = date(int(year), int(month), int(day))
years = today.year - birth.year
months = today.month - birth.month
days = today.day - birth.day
print(f"You are {years} years, {months} months and {days} days old.")
