#Type conversion
a = 2
b = 4.25

sum = a + b
print(sum) #Python automatically converts a to float bcoz float is superior to int
#Thus, type conversion is done automatically by Python


#Now, Let's see an example of explicit type conversion which is called type casting!

a = float("2")
b = 4.25
sum = a + b
print(type(a))
print(sum)

z = 3.14
a = str(a)
print(type(a))