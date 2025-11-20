class User:
    def __init__(self):
        self.userId = "Sravya"
        self.pin = "0556"


class Transaction:
    def __init__(self, type, amount):
        self.type = type
        self.amount = amount

    def __str__(self):
        return f"{self.type}: ₹{self.amount}"


def main():
    user = User()
    history = []
    balance = 10000.0
    dummyReceiverBalance = 0.0

    # Login
    print("Welcome to the ATM")
    enteredId = input("Enter User ID: ")
    enteredPin = input("Enter PIN: ")

    if enteredId != user.userId or enteredPin != user.pin:
        print("Invalid credentials. Access denied.")
        return

    choice = 0
    while choice != 5:
        print("\nATM Menu:")
        print("1. Transaction History")
        print("2. Withdraw")
        print("3. Deposit")
        print("4. Transfer")
        print("5. Quit")
        choice = int(input("Choose an option: "))

        if choice == 1:
            if not history:
                print("No transactions yet.")
            else:
                print("Transaction History:")
                for t in history:
                    print(t)

        elif choice == 2:
            withdrawAmt = float(input("Enter amount to withdraw: ₹"))
            if withdrawAmt > 0 and withdrawAmt <= balance:
                balance -= withdrawAmt
                history.append(Transaction("Withdraw", withdrawAmt))
                print(f"Withdrawn ₹{withdrawAmt}")
            else:
                print("Insufficient balance or invalid amount.")

        elif choice == 3:
            depositAmt = float(input("Enter amount to deposit: ₹"))
            if depositAmt > 0:
                balance += depositAmt
                history.append(Transaction("Deposit", depositAmt))
                print(f"Deposited ₹{depositAmt}")
            else:
                print("Invalid amount.")

        elif choice == 4:
            transferAmt = float(input("Enter amount to transfer: ₹"))
            if transferAmt > 0 and transferAmt <= balance:
                balance -= transferAmt
                dummyReceiverBalance += transferAmt
                history.append(Transaction("Transfer", transferAmt))
                print(f"Transferred ₹{transferAmt} to another account.")
            else:
                print("Transfer failed. Check amount and balance.")

        elif choice == 5:
            print("Thank you for using the ATM. Goodbye!")

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
