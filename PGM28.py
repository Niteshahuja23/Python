number = input("Enter a number: ")
if(number.isdigit()):
    number = int(number)
    if(number % 2 == 0):
        print(number, "is an Even Number.\n")
    else:
        print(number, "is an Odd Number.\n")
else:
    print("Please enter a valid number.")