class A:
    def fun(self):
        print("A")

class B(A):
    def fun(self):
        print("B")
        super().fun()

class C(A):
    def fun(self):
        print("C")
        super().fun()

class D(B, C):
    def fun(self):
        print("D")
        super().fun()


# Creating object of class D
d = D()

# Print MRO (Method Resolution Order)
print(D.mro())    # OR use: print(D.__mro__)

# Calling method
d.fun()
