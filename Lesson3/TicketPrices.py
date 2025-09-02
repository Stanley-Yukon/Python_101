print("Welcome to the roller coaster")

# You can ride roller-coaster regardless of age
# height must be > 120
bill=0

height = int(input("What is your height ? : "))

if height<120:
    print("NO ENTRY TO ROLLERCOASTER !")
else:
    age = int(input("What is your age ? : "))

    if age<12:
        bill+=5
    elif 12<age<=18:
        bill+=7
    else:
        bill+=12
    
    photos = input("You want photos ? : ")
    if photos=="yes":
        bill+=4
    #else:
    #    <--Something must be here IF you place else

print(f"Your total bill is ${bill}")


    




