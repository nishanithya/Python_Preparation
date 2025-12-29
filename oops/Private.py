class Person:
    __name = 'abx'   # private variable
    Name = 'tom'     # public variable

    def showName(self):
        print(self.Name)   # prints tom (public)

    @property
    def name(self):         # getter
        return self.__name

    @name.setter
    def name(self, value):  # setter
        self.__name = value


p = Person()

# Access private variable using property
print(p.name)      # ✔️ prints 'abx'

# Change private variable using setter
p.name = "Jerry"
print(p.name)      # ✔️ prints 'Jerry'

# Access public variable
print(p.Name)      # ✔️ prints 'tom'

# Calling method
p.showName()       # ✔️ prints 'tom'
