a = int(input("Enter a String"))
temp =a
revese = 0
while temp > 0:
    words = temp%10
    revese = revese*10+words
    temp //=10
print(revese)

if revese == a:
    print("It is a pallindrome")
else:
   print("It is not a pallindrome")
