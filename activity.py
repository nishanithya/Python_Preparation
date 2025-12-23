
percentage=float(input("Enter a percentage:"))
if(percentage>=80):
    print("A grade")
elif(percentage>=60):
    print("B grade")
elif(percentage>=40):
    print("C grade")
else:
    print("F")     
num=int(input("Enter a number:"))
for i in range(1,11):
    print(i,"*",num ,"=",i*num)     