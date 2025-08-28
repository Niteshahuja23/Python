# score = {}
# phy = int(input("Enter the phy score: "))
# score["physics"]= phy
# chem = int(input("Enter the chem score: "))
# score["chemistry"]= chem
# math = int(input("Enter the math score: "))
# score["mathematics"]= math

# print(score)

marks = {}

x = int(input("Enter phy: "))
marks.update({"physics": x})

x = int(input("Enter chem: "))
marks.update({"chemistry": x})

x = int(input("Enter math: "))
marks.update({"mathematics": x})

print(marks)
