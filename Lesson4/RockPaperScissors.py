import random

choices = [1,2,3]
COMChoice = random.choice(choices)

Player = " Player Wins "
Comp = " Computer Wins "

'''
    _______               ________                  _______
---'   ____)          ---'    ____)____         ---'   ____)____
      (_____)                   _______)_                   ____)
      (_____)                   _________)               ________)
      (____)                   _______)               (____)
---.__(___)           ---.__________)          ---.__(___)

   Rock                  Paper                      Scissors
'''

# Rock
print("    _______")
print("---'   ____)")
print("      (_____)")
print("      (_____)")
print("      (____)")
print("---.__(___)")

# Paper
print("    ________")
print("---'    ____)____")
print("           ______)")
print("          ________)")
print("         _______)")
print("---.__________)")

# Scissors
print("    _______")
print("---'   ____)____")
print("          ______)")
print("       __________)")
print("      (____)")
print("---.__(___)")

while(1):

    playerChoice = int(input("1.Rock\n2.Paper\n3.Scissors\n4.End Game\n"))
    print(" ( YOU )")
    if playerChoice==1:
        print("    _______")
        print("---'   ____)")
        print("      (_____)")
        print("      (_____)")
        print("      (____)")
        print("---.__(___)")
    elif playerChoice==2:
        print("    ________")
        print("---'    ____)____")
        print("           ______)")
        print("          ________)")
        print("         _______)")
        print("---.__________)")

    elif playerChoice==3:
        print("    _______")
        print("---'   ____)____")
        print("          ______)")
        print("       __________)")
        print("      (____)")
        print("---.__(___)")

    elif playerChoice==4:
        print("Game Ended")
        break

    else:
        print("Try again")
        continue

    print(" ( COMPUTER ) ")
    if COMChoice==1:
        print("    _______")
        print("---'   ____)")
        print("      (_____)")
        print("      (_____)")
        print("      (____)")
        print("---.__(___)")
    elif COMChoice==2:
        print("    ________")
        print("---'    ____)____")
        print("           ______)")
        print("          ________)")
        print("         _______)")
        print("---.__________)")

    elif COMChoice==3:
        print("    _______")
        print("---'   ____)____")
        print("          ______)")
        print("       __________)")
        print("      (____)")
        print("---.__(___)")

    if playerChoice == COMChoice:
        print("DRAW")
    elif (playerChoice == 1 and COMChoice == 3) or \
        (playerChoice == 2 and COMChoice == 1) or \
        (playerChoice == 3 and COMChoice == 2):
        print(Player)
    else:
        print(Comp)











