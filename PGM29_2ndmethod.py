a = (input("Enter first number: "))
if not a.isdigit():
    print("Invalid input! Exiting...")
    exit() #When Python hits exit(), the program terminates immediately.
           #Any code written after exit() inside the same block is never executed.
           #So in your case, a = int(a) after exit() is dead code, thus we wrote it outside of the if block
a = int(a)
b = (input("Enter second number: "))
if not b.isdigit():
    print("Invalid input! Exiting...")
    exit()
b = int(b)
c = (input("Enter third number: "))
if not c.isdigit():
    print("Invalid input! Exiting...")
    exit()
c = int(c)

if(a>=b and a>=c):
    print(a, "is the greatest of all three numbers!")
elif(b>=a and b>=c):
    print(b, "is the greatest of all three numbers!")
elif(c>=a and c>=b):
    print(c, "is the greatest of all three numbers!")
    