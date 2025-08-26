a = (input("Enter first number: "))
b = (input("Enter second number: "))
c = (input("Enter third number: "))

if(a.isdigit() and b.isdigit() and c.isdigit()):
    a = int(a)
    b = int(b)
    c = int(c)
    if(a>=b and a>=c):
        print(a, "is the greatest of all three numbers!")
    elif(b>=a and b>=c):
        print(b, "is the greatest of all three numbers!")
    elif(c>=a and c>=b):
        print(c, "is the greatest of all three numbers!")
else:
    print("Please enter valid numbers.")