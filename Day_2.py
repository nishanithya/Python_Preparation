n=input("Enter a char: ")
while(n!='q'):
    n=input("Enter a char: ")
else:
    print("You have entered q, exiting loop")
n=' '
print("Second chance: ")
while True:
    n=input("Enter a char: ")
    if(n=='q'):
        #print("You have entered q, exiting loop")
        break
else:
    print("This will never be printed")


