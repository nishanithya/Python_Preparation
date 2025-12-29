# overriding
class A:
    def fun(self):
        print("I am a Base class, I have all the powers for child class.")

class B(A):
    def fun(self):
        print("I need more energy..")

class C(A):
    pass

class D(B, C):
    pass


b = B()
b.fun()

print("B is a sub class of A:", issubclass(B, A))
print("C is a subclass of B:", issubclass(C, B))
print("D is a subclass of B and C:", issubclass(D, (B, C)))
print("b is an object of B:", isinstance(b, B))
