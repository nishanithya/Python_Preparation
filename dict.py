# #Dictionary
# #defnition: A dictionary is a collection of key-value pairs where each key is unique and maps to a specific value.
# #syntax: dict_name={key1:value1,key2:value2,...}
# #key must be immutable types like string,number,tuple
# #value can be of any data type
# #we use {}or dict() to create a dictionary
# d={}
# print(type(d))
# d1=dict()

# #create a dic of student with rollno key and name as val
# d2={1:'nithiya',2:'nisha',3:'neha'}
# print(d2)
#ask the user to enter rollno and name of 3 students and store in dictionary
d3={}
for i in range(3):
    rollno=int(input("Enter rollno:"))
    name=input("Enter name:")
    d3[rollno]=name
print(d3)
d4=d3.copy()    