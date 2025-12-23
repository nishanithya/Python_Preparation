n=int(input("Enter a number "))
match n:
    case 1:
        print("You have entered one")
    case 2:
        print("You have entered two")
    case 3:
        print("You have entered three")    
    case _:
        print("You have entered a number other than 1,2,3")    