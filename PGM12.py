#How to take inputs in python
input("Enter your name: ")

val = input("Enter any value: ")
print(type(val), val)

val = int(input("Enter any value: ")) #We need to do type conversion as input() returns string always!
# eg. if user enters 5, the interpreter treats it as a string "5", hence, we need to typecast it to int
print(type(val), val)