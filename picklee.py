import pickle

col=['red','green','blue']
x=pickle.dumps(col)
print("Object Serialized:",x)

y=pickle.loads(x)
print("Object Deserialized:",y)
print(type(y))
