# class Person:
#     @staticmethod
#     def msg(name):
#         print(name,": Welcome")
#     def fun(self):
#         print("I m")


# P=Person() 
# Person.msg("NITHIYA")
# P.fun()           


#write a class shop count how many products are in shop
class Shop:
    count = 0  
    def __init__(self, name):
        self.name = name
        Shop.count += 1   
    @staticmethod
    def total_products():
        print("Total products:", Shop.count)
p1 = Shop("Milk")
p2 = Shop("Bread")
p3 = Shop("Sugar")
Shop.total_products()

