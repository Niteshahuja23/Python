#Conditional statements:
#if-elif-else
try:
    age = int(input("Enter your age:"))

    if age < 18 & age >= 0:
        print("You can't vote")
        print("You can't drive")
    elif age >= 18 & age < 100:
        print("You can vote")
        print("You can drive")

except ValueError:
    print("Invalid input! Please enter a valid age.")