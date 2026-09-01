import calendar

print("===== Calendar Program =====")
print("1. Show a month")
print("2. Check if a year is a leap year")
print("3. Show the entire year")

choice = int(input("Enter your choice: "))

if choice == 1:
    year = int(input("Enter year: "))
    month = int(input("Enter month (1-12): "))

    if 1 <= month <= 12:
        print(calendar.month(year, month))
    else:
        print("Invalid month!")

elif choice == 2:
    year = int(input("Enter year: "))

    if calendar.isleap(year):
        print(year, "is a leap year.")
    else:
        print(year, "is not a leap year.")

elif choice == 3:
    year = int(input("Enter year: "))
    print(calendar.calendar(year))

else:
    print("Invalid choice!")