#Enter two number and try to divide one by anothee
#if denominator is zero it will raise an exception
try:
    a=int(input("Enter numerator: "))
    b=int(input("Enter denominator: "))
    result=a/b
    print("Result is:",result)
except:
    print("Denominator cannot be zero")
#-----------------------------------------------------------

try:
    a = int(input("Enter a number: "))
    b = int(input("Enter another number: "))
    if b==0:
        raise ArithmeticError("Denominator cannot be zero")  # Manually raising exception
    result = a / b
    print("Result:", result)

except ValueError as v:
    print(v, "\nFormat is not correct")      # Wrong input like 'abc'

except ZeroDivisionError:
    print("Division by zero is not allowed.")  # b = 0 case

except Exception:
    print("Some other error occurred")         # Any other errors

finally:
    print("Finally program finished") 
#-------------------------------------------
try:
    f=open("file1.txt","w")
    try:
        f.write("Helo World")
    except:
        print("Error in writing to file")
    finally:
        f.close()
except       :
    print("Error in opening file")     