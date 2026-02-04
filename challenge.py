import random

while True:
    num = random.randint(1,10)
    print("Guess a number between (1-10) :")
    if(int(input())==num):
        print("Congratulations! You guesseed it right!🫨✅ ")
        break
    else:
        print("Wrong! Please Try again!😂😂❌")