#*a = int(input("Enter a number: "))
temp = a
sum = 0
while temp>0:
    digits = temp%10
    sum += digits**3
    temp //= 10
if sum == a:
    print("IT is a amstrong number")
else:
    print("It is not a amstrong number")



