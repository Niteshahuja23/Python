#Slicing:
#Format: str[starting index : ending index]
#starting index is included in the slice and ending index is excluded
str = "Ahuja Nitesh" #string indexing starts from 0
print(str[0:5]) #Ahuja
print(str[0:4]) #Ahuj
print(str[6:13]) #Nitesh
print(str[6:len(str)]) #Nitesh
#length of string is 13 and the last index is 12 bcoz we start counting from 0!
print(str[6:]) #Nitesh
print(str[:5]) #Ahuja