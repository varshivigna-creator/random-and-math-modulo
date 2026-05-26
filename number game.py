import random
playing = True
number=str(random.randint(0,9))
print ("i'll generate a number between 0-9 ,you will guess one number once")
print("this game ends when you win")
print("Best of luck!")

while playing:
    guess =input("enter your guess")
    if number==guess:
        print("condragulations, you gussed it right")
        print("the number you gussed and the answer was:",number)
        break

    else:
        print("you are worng try it next time")