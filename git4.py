class ATM:
    def __init__(self, account_holder, pin, balance=0):
        self.account_holder = account_holder
        self.pin = pin
        self.balance = balance

    def check_balance(self, entered_pin):
        if entered_pin == self.pin:
            print(f"Current Balance: ${self.balance}")
        else:
            print("Incorrect PIN!")

    def deposit(self, amount, entered_pin):
        if entered_pin == self.pin:
            self.balance += amount
            print(f"${amount} deposited successfully.")
            print(f"New Balance: ${self.balance}")
        else:
            print("Incorrect PIN!")

    def withdraw(self, amount, entered_pin):
        if entered_pin == self.pin:
            if amount <= self.balance:
                self.balance -= amount
                print(f"${amount} withdrawn successfully.")
                print(f"New Balance: ${self.balance}")
            else:
                print("Insufficient balance")
        else:
            print("Incorrect PIN!")

    def change_pin(self, old_pin, new_pin):
        if old_pin == self.pin:
            self.pin = new_pin
            print("PIN changed successfully.")
        else:
            print("Old PIN incorrect!")

my_atm = ATM("MEDHASVI", 1034, 5000)

my_atm.check_balance(1034)

my_atm.deposit(2000, 1034)

my_atm.withdraw(3000, 1034)

my_atm.withdraw(1500, 1034)

my_atm.change_pin(1034, 9696)

my_atm.check_balance(9696)
