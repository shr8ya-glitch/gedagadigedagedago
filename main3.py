a=int(input("enter age"))
try:
    while a %2==0:
        print("Even age")
        break
except:
    print("value error")