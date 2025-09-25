import datetime

name = input("Enter your name: ")
age = int(input("Enter your age: "))

current_year = datetime.datetime.now().year
year_100 = current_year + (100 - age)

print("Hello, " + name + "! You will turn 100 years old in the year", year_100)
