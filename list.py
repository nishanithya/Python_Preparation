# a=[]
# print(type(a))
# a1=list()
# print(type(a1))
# a2=[1,2,3,4,5]
# print(a2)
# a3=["hi",10,2.5,True]
# print(a3,len(a3))
# for item in a3:
#     print(item,end="-")

A = [[1,2],[3,4,5],6,[7,8]]
print(A)

for item in A:
    if isinstance(item, list):     
        for element in item:
            print(element, end="-")
    else:
        print(item, end="-")
else:
    print("\b")#backspace to remove last hyphen

L=[]
for i in range(5):
    L.append(input("Enter an Alphabet:"))
L.insert(2,'Z')
print(L.index(0))    
print(L)
#zip
list1=['a','b','c']
list2=[1,2,3]    
zipped=zip(list1,list2)
print(list(zipped))
#list comprehension
#syntax->new list=[expression for item in iterable if condition==True]
squares=[x**2 for x in range(10)]