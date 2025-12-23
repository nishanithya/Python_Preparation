num=int(input("Enter a palindrome number:"))
rev=0
temp=num
while(num>0):
    digit=num%10
    rev=rev*10+digit
    num=num//10
if(temp==rev):
    print("Palindrome ")
else:
    print("Not a palindrome")    
