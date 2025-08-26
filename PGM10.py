#arithmetic operation
a=5
b=2
print(a+b)
print(a-b)
print(a*b)
print(a/b)
print(a%b)  #remainder
print(a**b)  #power a^b
print(a//b)  #floor division

#relational/comparison operators (always gives/returns a boolean value as output)
a = 50
b = 20
print(a == b)  # equal to
print(a != b)  # not equal to
print(a > b)   # greater than
print(a < b)   # less than
print(a >= b)  # greater than or equal to
print(a <= b)  # less than or equal to

#one more example:
a = 10
b = 10
print(a == b)  # equal to
print(a != b)  # not equal to
print(a > b)   # greater than
print(a < b)   # less than
print(a >= b)  # greater than or equal to
print(a <= b)  # less than or equal to

#assignment operators
num=14
num +=5
print("num is :", num)
num -=5
print("num is :", num)
num *=5
print("num is :", num)
num /=5
print("num is :", num)
num %=5
print("num is :", num)
num **=5
print("num is :", num)
num //=5
print("num is :", num)

#Logical operators
a = 50
b = 30
print(not True)
print(not False)
print(not (a>b))

val1= True
val2= False
print("AND operator:",val1 and val2) # both must be true
print("OR operator:",val1 or val2)

print("OR operator:",(a==b) or(a>b))