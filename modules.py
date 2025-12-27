import math
import random 
# print(math.pow(2,5))
# print(math.sqrt(3))
# print(random.randrange(1,100))

gifts=['chocolate','flowers','cards','cake']
opt=random.randint(1,len(gifts))
print("Option selected:",opt)
print(gifts[opt-1])