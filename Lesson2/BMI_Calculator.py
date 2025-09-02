print("Welcome to BMI Calcualtor")

weight = int(input("Enter Your Weight : "))
height = float(input("Enter Your Height : "))

bmi = (weight/(height*height))
bmi_as_int = float(weight/(height*height))
#!............^ FLOAT !!!

#Decimal Precision
bmi_2dp = round(bmi,2)
bmi_3dp = round(bmi,3)
print("Your BMI is : "+str(bmi))
print("Your BMI is : "+str(bmi_2dp))

#FORMATTED STRINGS, ( LIKE C-ish )
print(f"Your BMI is : {bmi_3dp}")
print(f"Because of Formatted {5}tr{1}ngs...{1} can {True} do this !")