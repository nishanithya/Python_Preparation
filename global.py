count = 0   # global variable

def increment():
    global count
    count = count + 1
    print(count)

increment()
increment()
