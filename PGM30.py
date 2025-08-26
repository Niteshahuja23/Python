a = input("Enter first number:")
if not a.isdigit():
    print("Invalid input! Exiting...")
    exit()
a = int(a)

b = input("Enter second number:")
if not b.isdigit():
    print("Invalid input! Exiting...")
    exit()
b = int(b)

c = input("Enter third number:")
if not c.isdigit():
    print("Invalid input! Exiting...")
    exit()
c = int(c)

d = input("Enter fourth number:")
if not d.isdigit():
    print("Invalid input! Exiting...")
    exit()
d = int(d)

if(a>=b and a>=c and a>=d):
    print(a, "is the greatest of all four numbers!")
elif(b>=a and b>=c and b>=d):
    print(b, "is the greatest of all four numbers!")
elif(c>=a and c>=b and c>=d):
    print(c, "is the greatest of all four numbers!")
elif(d>=a and d>=b and d>=c):
    print(d, "is the greatest of all four numbers!")