import random
user_availability = str(input("Would you like to play the lucky roll game? "))

if user_availability == "yes":
    roll_dice = str(input("Would you like to roll the dice? "))
    if roll_dice == "yes":
        rand_num = random.randint(1, 500)
        print(rand_num)
        if rand_num % 2 == 0:
            print("You won! Your bet will be doubled")
        else:
            print("Sorry, you lost. Your bet will be reduced by half.")
    else:
        print("Sure, your bet will not be charged.")

else:
    print("No problem. You may play next time.")