import datetime

year = int(input())
month = int(input())
day = int(input())

birth_date = datetime.date(year, month, day)
today = datetime.date.today()

age = today.year - birth_date.year

if (today.month, today.day) < (birth_date.month, birth_date.day):
    age -= 1

print(age)