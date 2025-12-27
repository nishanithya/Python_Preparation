# def decorator(func):
#     def inner():
#         print("First")
#         func()
#         print("Last")
#     return inner
# @decorator  
# def welcome():
#     print("Welcome all")

# welcome()

def capital(func):
    def inner():
        return func().upper()
    return inner

@capital
def name():
    return "hello world"
print(name())