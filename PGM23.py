str = "i am a coder."
print(str.endswith("er."))
print(str.endswith("z"))
print(str.startswith("i am"))

print(str.capitalize())
print(str) #str.capitalize makes a new string in which changes takes place, and hence the original string remains unchanged.

str = str.capitalize()
print(str)

str1 = "I am studying Python in VS Code."
print(str1.replace("o", "a"))
print(str1.replace("o", "a", 1)) # The third argument is the number of times to replace the character.
print(str1.replace("Python", "Javascript"))

str1 = "I am studying Python in VS Code."
print(str1.find("Python")) # Returns the index of the first occurrence of the substring.
print(str1.find("Java")) # Returns -1 if the substring is not found. negative indexing is only used while splicing, rest while dealing with string, u have to consider positive indexing from 0.
print(str1.find("s"))
print(str1.count("n"))