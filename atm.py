from abc import ABC, abstractmethod

class BankAccount(ABC):
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.__balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("Enter a positive deposit amount")
        else:
            self.__balance += amount
    @abstractmethod
    def withdraw(self, amount):
        if amount <= 0:
            print("Enter a positive amount")
        elif amount > self.__balance:
            print("Insufficient balance")
            return "Insufficient balance"
        else:
            self.__balance -= amount

    def get_balance(self):
        return self.__balance
class SavingsAccount(BankAccount):
    def withdraw(self, amount):
        if amount > 10000:
            print("Withdrawal limit is 10000")
        else:
            return super().withdraw(amount)

if __name__ == "__main__":

    while True:
        try:
            opening_balance = int(input("Enter opening balance: "))
            if opening_balance < 0:
                print("Balance cannot be negative")
            else:
                break
        except ValueError:
            print("Please enter a valid number")
    name = input("Enter account holder name: ")
    account1 = SavingsAccount(name, opening_balance)
    for attempt in range(3):
        pin = input("Enter your PIN: ")

        if pin == "1234":
            print("PIN verified successfully!")
            break
        else:
            print("Incorrect PIN")

    else:
        print("Too many attempts. Access denied.")
        exit()
    while True:
        print("\nWelcome to ATM")
        print("1. Deposit")
        print("2. Withdraw")
        print("3. Check Balance")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                deposit_amount = int(input("Enter deposit amount: "))
                account1.deposit(deposit_amount)
                print("Current balance:", account1.get_balance())
            except ValueError:
                print("Please enter a valid number")

        elif choice == "2":
            try:
                amount = int(input("Enter withdraw amount: "))
                account1.withdraw(amount)
                print("Current balance:", account1.get_balance())
            except ValueError:
                print("Please enter a valid number")

        elif choice == "3":
            print("Current balance:", account1.get_balance())

        elif choice == "4":
            print("Thank you for using ATM!")
            break

        else:
            print("Invalid choice")