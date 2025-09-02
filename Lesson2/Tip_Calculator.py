print("Welcome to tip calculator !")

NUM_ppl = int(input("How many people ? : "))
bill = float(input("How much was the bill ? : "))
tip_percent = float(input("tip% ? : "))

#!..........^ DELCARE TYPE CASTS

payable = (bill/NUM_ppl)
tip = (payable/100)*tip_percent

print(f"The total tip YOU PAY is {tip}")