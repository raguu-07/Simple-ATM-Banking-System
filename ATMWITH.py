pin = int(input("Enter your 4-digit PIN: "))
balance = 10000

if pin == 1234:
    print("Login Successfully!")

    while True:
        print("\nSample ATM Banking System")
        print("1. Check Balance")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Exit\n")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            print("Available Balance: Rs.", balance)

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))

            if amount > 0:
                balance = balance + amount
                print("Deposit Successful!")
                print("Updated Balance: Rs.", balance)
            else:
                print("Invalid Amount!")

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))

            if amount > 0 and amount <= balance:
                balance = balance - amount
                print("Withdrawal Successful!")
                print("Remaining Balance: Rs.", balance)
            else:
                print("Insufficient Balance or Invalid Amount!")

        elif choice == 4:
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid Choice! Please try again.")

else:
    print("Invalid PIN!")
