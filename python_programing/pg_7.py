#prime number checker
a = int(input("Enter a number : "))
if(a%2==0 or a%3==0 or a%5==0 or a%7==0 ):
    print("It is not a prime number ")
else:
    print("It is a prime number : ",a)