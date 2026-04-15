import random 

while True: 

    input("Press Enter to roll the dice...") 

   player = random.randint(1, 6) 

    computer = random.randint(1, 6) 

    print("You rolled:", player) 

    print("Computer rolled:", computer) 

    if player > computer: 

        print("You win!") 

    elif computer > player: 

        print("Computer wins!") 

    else: 

        print("It's a tie!") 

    choice = input("Play again? (yes/no): ").lower() 

    if choice != 'yes': 

        break 

print("Game Over!") 
