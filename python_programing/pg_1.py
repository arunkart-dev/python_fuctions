
#calculator program

a = int(input("Enter a number 1: "))
b = int(input("Enter a number 2"))
def add():
    c = a+b
    print("Addition result ",c)
def sub():
    c = a-b
    print("Subraction result ",c)
def mul():
    c = a*b
    print("Mutiply result ",c)
def div():
    c = a/b
    print("Divion result ",c)
while True:
    print("1) Add 2) Sub 3)Mul 4) Div 5) Exit")
    choice = int(input("Enter choice"))
    if(choice == 1):
        print(add())
    elif(choice == 2):
        print(sub())
    elif(choice == 3):
        print((mul()))
    elif(choice == 4):
        print(div())
    else:
        print("Calculater exit")
        break