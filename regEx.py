'''
Docstring for regEx

\d :digit
\w:word
\s:whitespace
^:start of the string
$:end of the string
*:zero or more occurrences
+:one or more occurrences
.:any character except newline
?:zero or one occurrence
'''

# import re
# x=(re.match(r"start","start moon start"))
# print("Matched string:",x.group())


# x=(re.search(r"moon","start moon start"))
# print("Searched string:",x.group())


# phone = input("Enter your mobile No: ")
# n = re.match(r'\d{10}', phone)
# if n:
#     print('valid phone number')
# else:
#     print('Invalid phone Number')



# num=input("enter your mobile number:")
# x=re.findall(r'\d+',num)
# print(x)


import re
def capitalize(func):
    def inner(name):
        return func(name).upper()
    return inner


@capitalize
def upper(name):
    return name


a=input("enter name age and country: ")
x=re.split(r'\s+',a)
age=x[-2]
country=x[-1]
name=" ".join(x[:-2])


print(f"from {age} years {upper(name)} is living in {country}")