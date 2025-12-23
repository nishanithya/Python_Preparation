#tuple
#definition->tuple immutable
t=tuple()
print(type(t))

t=(1,2,3,4,5)
print(t)
print(t[1])
#it is impossible to change tuple elements
#inorder to change we can convert tuple to list and then back to tuple
t1=list(t)
t1[2]=10
t=tuple(t1)