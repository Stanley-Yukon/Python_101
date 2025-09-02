#Pizzas have SIZE, PEPPERONI, EXTRA CHEESE
#PEPPERONI EXTRA COST IS DEPENDENT ON PIZZA SIZE
#Bill depends on distance from Pizza Place

print("Hello, welcome to Python Pizza !")

#* LOGICAL OPERATORS = or, and, not

bill = 0
size = input("What size Pizza you want ?\n1.Large : $12\n2.Medium : $9\n3.Small : $5\n")
if size == "Large"or size==1:
    bill +=12
elif size == "Medium"or size==2:
    bill +=9
elif size == "Small"or size==3:
    bill +=5
else:
    print("Try again BRUH")

pepe = input("You want Pepperoni ? Y/N : ")

if pepe == 'y' or pepe == 'Y':#* if pepe.lower() == y  <<USE .lower() str function>>
    if bill==12:
        bill+=6
    elif bill==9:#! Elif(s) will still get skipped even if True
        bill+=4
    elif bill==5:
        bill+=2
    else:#NOT NEEDED
        bill = bill#NOT NEEDED
else:#NOT NEEDED
    bill = bill# NOT NEEDED

print(f"Your bill is ${bill}")







