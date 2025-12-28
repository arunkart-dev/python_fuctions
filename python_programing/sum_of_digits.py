def sumofdigits():
    print("Welcome to sum of digits")
    a = int(input("Enter a digits"))
    temp1 = a
    sum1 =0
    while temp1 > 0:
        digits1 = temp1%10
        sum1 = sum1 + digits1
        temp1 //= 10
    print(sum1)
sumofdigits()