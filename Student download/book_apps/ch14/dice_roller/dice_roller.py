from dice import Dice, Die

def main():
    print("The Dice Roller program")
    print()

    # get number of dice from user
    count = int(input("Enter the number of dice to roll: "))

    # create Die objects and add to Dice object
    dice = Dice()
    for i in range(count):
        die = Die()
        dice.addDie(die)

    choice = "y"
    while choice.lower() == "y":        
        # roll the dice 
        dice.rollAll()
        # get sum of all dice
        total = dice.getSum()
        print(f"Total of all dice: {total}")

         # display to the user
        print("YOUR ROLL: ", end="")
        for die in dice.list:
            print(die.getValue(), end=" ")
        print("\n")
        

        if total>= 15:
            print("You win!")
            break
        else:
            print("You lose!")
    

       
        
        #choice = input("Roll again? (y/n): ")
        
    print("Bye!")

if __name__ == "__main__":
    main()
