import random
num=random.randint(1,10)
while (guess := int(input("guess the number from 1 to 10 : "))) !=num:
    print("try agin, you guessed wrong ")
print("you guessed right")