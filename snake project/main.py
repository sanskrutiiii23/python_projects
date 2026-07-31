import random

computer = random.choice(["rock", "paper", "scissors"])

you = (input("enter your choice: "))


print(f"Computer chose: {dict[computer]}")
print(f"You chose: {dict[you]}")


if(computer == you):
    print("Draw!")

else:    
    if(you == "rock" and computer == "scissors"):
        print("You win!")

    elif(you == "paper" and computer == "scissors"):
        print("You lose!")
    

    elif(you == "scissors" and computer == "rock"):
        print("You lose!")   

    elif(you == "paper" and computer == "rock"):
        print("You win!")   

    elif(you == "rock" and computer == "paper"):
        print("You lose!")

    elif(you == "scissors" and computer == "paper"):
        print("You win!")

    else:
        print("something went wrong!")