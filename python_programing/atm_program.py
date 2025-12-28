#atm program
pin = int(input("Enter pin"))
def checkpin():
    if pin == 1234:
        print("Welcome to ATM")
    else:
        print("Invalid pin")
def checkbalamce():
    print("Welcome to balamnce screen")
    balance = 2000
    print("The balance amount in the account is ",balance)
def withdraw():
    print("Welcome to withdraw screen")
    totalamount = 40000
    print("The total amount is ",totalamount)
    print("Enter the amount you need to withdraw ..")
    withdrawamt = int(input("Enter amount"))
    print(withdrawamt)
    finalamt = totalamount - withdrawamt
    print("Balance amount ",finalamt)


while True:
    print("Enter 1)checkpin 2)checkbalance 3)withdraw")
    choice = int(input("Enter a choice"))
    if choice == 1:
        checkpin()
    elif choice == 2:
        checkbalamce()
    elif choice == 3:
        withdraw()
    else:
        break


