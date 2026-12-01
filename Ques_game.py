import random

def Guessing():
    wins1 = 0
    while True:
        accepted_numbers1 = 1, 2, 3, 4, 5, 6, 7, 8, 9, 10
        ques1 = input("Ques 1-10:")
        answer1 = int(random.randint(1,10))
        try:
            ques1 = int(ques1)
        except ValueError:
            pass
        if ques1 == answer1:
            wins1 = wins1 + 1
            print("You Win")
        elif ques1 == "Exit":
            break
        elif ques1 in accepted_numbers1 and ques1 != answer1:
            print("You lose")
        else:
            print(f"You can only use {accepted_numbers1} or 'Exit' to exit")
        print(f"Wins {wins1}")