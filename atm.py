print("=============ATM=============")
print("1. Check Balance")
print("2. Deposit money")
print("3. Withdraw money")
print("4. Exit")
balance=1000
PIN="1234"
your_pin=input("Enter your PIN: ")
if your_pin!=PIN:
    print("Incorrect PIN! Exiting...")
    exit()
else:
    print("PIN accepted. You can proceed with your transactions.")
    choice=input("which service do you want to use?(1/2/3/4) ")
    print("-----------------------------")
    if choice=="1":
        print(f"Your balance is ${balance}")
    elif choice=="2":
        amount=int(input("Enter the amount to deposit: "))
        if amount<=0:
            print("Invalid amount!")
        else:
            balance+=amount
            print(f"Your new balance is ${balance}")
    elif choice=="3":
        amount=int(input("Enter the amount to withdraw: "))
        if amount<=0:
            print("Invalid amount!")
        elif amount>balance:
            print("Insufficient balance!")
        else:
            balance-=amount
            print(f"Your new balance is ${balance}")
    elif choice=="4":
        print("Thank you for using our ATM!")
    else:
        print("Invalid choice! Please select a valid option.")
print("=============ATM=============")
