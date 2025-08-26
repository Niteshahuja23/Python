#Strings in python are immutable!
#This means that once a string is created, it cannot be changed. If you want to modify a string, you have to create a new one.

#Lists in python are mutable!
#This means that we can change, add, or remove elements from a list after it has been created.

#eg.

str = "Hello"
print(str[0])
# str[0] = "h" #This will give an error because strings are immutable

student = ["Karan", 95.4, 17, "Delhi"]
print(student[0])
student[0] = "Arjun" #This will work because lists are mutable
print(student)