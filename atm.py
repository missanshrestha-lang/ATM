print("="*21 + "ATM" + "="*21)
balance=1000
PIN="977_7"
your_pin=input("Enter your PIN: ")
if your_pin!=PIN:
    print("Incorrect PIN! Exiting...")
    exit()
else:
    print("PIN accepted. You can proceed with your transactions.")
    while True:
        print("1. Check Balance")
        print("2. Deposit money")
        print("3. Withdraw money")
        print("4. Exit")
        choice=input("which service do you want to use?(1/2/3/4) ")
        print("-"*45)
        if choice=="1":
            print(f"Your balance is ${balance}")
            print("-"*45)
        elif choice=="2":
            amount=int(input("Enter the amount to deposit: "))
            if amount<=0:
                print("Invalid amount!")
                print("-"*45)
            else:
                balance+=amount
                print(f"Your new balance is ${balance}")
                print("-"*45)
        elif choice=="3":
            amount=int(input("Enter the amount to withdraw: "))
            if amount<=0:
                print("Invalid amount!")
                print("-"*45)
            elif amount>balance:
                print("Insufficient balance!")
                print("-"*45)
            else:
                balance-=amount
                print(f"Your new balance is ${balance}")
                print("-"*45)
        elif choice=="4":
            print("Thank you for using our ATM!")
            print("-"*45)
            exit()
        else:
            print("Invalid choice! Please select a valid option.")
print("="*21 + "ATM" + "="*21)
