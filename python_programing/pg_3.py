#find the largest number
a = int(input("Enter a number 1 "))
b = int(input("Enter a number  2 "))
c = int(input("Enter a number 3 "))
if(a>0):
    if(a>b):
        print("A is largest number")
    elif(a<b):
        print("A is smaller number")
    elif(b>a):
        print("B is largest number")
    elif(b<a):
        print("B is smallest number")
    elif(c>a):
        print("C is largest number")
    elif(c<a):
        print("C is smallest number")
else:
    print("Invalid number")