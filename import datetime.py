import datetime

class ATM:
    def __init__(self):
        self.pin = ""
        self.balance = 0
        self.transaction_history = []
        self.daily_withdrawal_limit = 20000
        self.menu()

    def menu(self):
        while True:
            print("\n--- ATM MENU ---")
            print("1. Create/Change PIN")
            print("2. Deposit Amount")
            print("3. Withdraw Amount")
            print("4. Check Balance")
            print("5. View Transaction History")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == '1':
                self.create_or_change_pin()
            elif choice == '2':
                self.deposit_amount()
            elif choice == '3':
                self.withdraw()
            elif choice == '4':
                self.check_balance()
            elif choice == '5':
                self.show_transactions()
            elif choice == '6':
                print("Thank you for using ATM. Goodbye!")
                break
            else:
                print("Invalid choice. Please try again.")

    def create_or_change_pin(self):
        if self.pin:
            if not self.verify_pin():
                return
        new_pin = input("Enter new PIN: ")
        confirm_pin = input("Confirm new PIN: ")
        if new_pin == confirm_pin:
            self.pin = new_pin
            print("PIN set successfully!")
        else:
            print("PINs do not match. Try again.")

    def deposit_amount(self):
        if self.verify_pin():
            try:
                amount = int(input("Enter deposit amount: "))
                if amount > 0:
                    self.balance += amount
                    self.record_transaction("Deposit", amount)
                    print(f"₹{amount} deposited successfully.")
                else:
                    print("Amount must be positive.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def withdraw(self):
        if self.verify_pin():
            try:
                amount = int(input("Enter withdrawal amount: "))
                if amount <= 0:
                    print("Invalid withdrawal amount.")
                elif amount > self.balance:
                    print("Insufficient balance.")
                elif amount > self.daily_withdrawal_limit:
                    print(f"Withdrawal limit exceeded. Max: ₹{self.daily_withdrawal_limit}")
                else:
                    self.balance -= amount
                    self.record_transaction("Withdraw", amount)
                    print(f"₹{amount} withdrawn successfully.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def check_balance(self):
        if self.verify_pin():
            print(f"Your current balance is: ₹{self.balance}")

    def show_transactions(self):
        if self.verify_pin():
            if not self.transaction_history:
                print("No transactions yet.")
            else:
                print("\n--- Transaction History ---")
                for t in self.transaction_history:
                    print(f"{t['time']} - {t['type']}: ₹{t['amount']}")

    def verify_pin(self):
        for attempt in range(3):  # 3 attempts allowed
            entered_pin = input("Enter your PIN: ")
            if entered_pin == self.pin:
                return True
            else:
                print(f"Incorrect PIN. Attempts left: {2 - attempt}")
        print("Too many incorrect attempts. Access denied.")
        return False

    def record_transaction(self, t_type, amount):
        self.transaction_history.append({
            "time": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "type": t_type,
            "amount": amount
        })


# Run the ATM
ATM()
