answer = input("You want to play this game? [yes/no]: ")
if answer == "yes":
    print("------------Welcome to the game-------------")
    answer=input("Do you want to go in Jungle or Cave? [Jungle/Cave]: ")
    if answer== "Jungle":
        print("You see the Tiger")
    elif answer=="Cave":
        print("You see the bear infront of you")
        answer=input("You want to fight the bear [yes/no] : ")
        if answer=="yes":
            print("you are die")
        elif answer=="no":
         print("Run! you are still a live")

else:
    print("The game is end")