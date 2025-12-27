# x="hello"

# assert x=="hello"

# assert x=="welcom"

# print("All assertions passed")

try:
    n = int(input("Enter a numerator: "))
    d = int(input("Enter a denominator: "))
    
    assert d != 0, "Denominator cannot be zero"
    
    print("Result is:", n / d)

except AssertionError as e:
    print(e)

num=int(input("Numerator: "))
den=int(input("Denominator: "))
assert den!=0, "divide by 0 not possible"
print("Division is possible")


def color_length(product):
    assert len(product) != 0, "Empty list"
    return len(product)

color = ['red', 'green', 'yellow', 'pink']
print(color_length(color))   # Works fine

fruits = []
print(color_length(fruits))  # Raises AssertionError
