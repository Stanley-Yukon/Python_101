print("Welcome to the ROllER-COASTER")

height = int(input("What is your height in cm ? : "))

if height<=120:
    print("LMAO")
else:
    print("Okay get on")

#* ^ NOTE THE INDENTATION !!!
#* NOTE the usage of (:) to denote brackets

print()
print("Nested If-Else Statements")
money = int(input("How much money do you have ? : "))

if height<=120:
    if money>50:
        print("Okay...I can close one eye")
    else:
        print("Poor & Short !!?... Pick a struggle")
else:
    print("I already said get on !!!")

print()
print("if/ else/ elif")
#! If-Else...I don't want to bypass anything. 
#! E.g. When I am > 120cm, I will not get asked for money

if height<=120:
    if money>50:
        print("Okay...I can close one eye")
    else:
        print("Poor & Short !!?... Pick a struggle")

#elif acts as a TURE "Second chance"
#Evaluate a second condition independent of first
elif money>50:
    print("Tall & Rich too huh...")

else:
    print("Too bad I couldn't get any")
