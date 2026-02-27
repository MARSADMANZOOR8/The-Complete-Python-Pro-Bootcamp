if __name__ == '__main__':
    print("Welcome to Treasure Island")
    print("Your mission is to find the treasure.")

    path1 = input("Choose the direction Left or Right: ").lower()
    if path1 == "right":
        print("Game over")
    elif path1 == "left":
        path2 = input("Do you want to swim or wait? ").lower()
        if path2 == "swim":
            print("Game over")
        elif path2 == "wait":
            doorColor = input("Which door? Blue, Red, or Yellow: ").lower()
            if doorColor == "blue" or doorColor == "red":
                print("Game over")
            elif doorColor == "yellow":
                print("You Win!")
            else:
                print("Invalid choice. Game over.")
    else:
        print("Invalid direction. Game over.")
