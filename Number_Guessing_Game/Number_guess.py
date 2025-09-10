import random

print("------------- Welcome to Number Guessing Game -------------")

while True:
    option=input("Do you want to play this game? (y/n): ").lower()
    if option=='n':
        print("Exit the Game...")
        break
    elif option=='y':
        computer_choice=random.randint(1,100)
        print(computer_choice)
        while True:
            if option=='n':
                break
            user_choice=int(input("Guess any Number between 1 to 100: "))
            if user_choice==computer_choice:
                print("Congratulations!! Your guess is correct.")
            elif user_choice>computer_choice:
                print("Too High!.")
            elif user_choice<computer_choice:
                print("Too Low!.")
            user_choice2=input("Do you want to play this game again? (y/n)").lower()
            if user_choice2=='n':
                print("Thanks😊 for playing this game...")
                break
            elif user_choice2!='y':
                print("Invalid choice")
                break

    else:
        print("Invalid choice!")
    