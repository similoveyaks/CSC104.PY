from Account import Account


class Savings(Account):

    def __init__(self, owner, balance=0):
        super().__init__(owner, balance)

        self.interest_rate = 0.02
        self.withdraw_limit = 100

    # Overriding withdraw method
    def withdraw(self, amount):

        if amount > self.withdraw_limit:
            print("Withdrawal amount exceeds $100 limit.")

        else:
            super().withdraw(amount)

    def apply_interest(self):

        interest = self.get_balance() * self.interest_rate

        self.deposit(interest)

        print(f"Interest of {interest} applied. New balance: {self.get_balance()}")


# Testing the Savings account
print("----Savings Account----")

savings = Savings("Alice", 1000)

print(f"Initial balance: {savings.get_balance()}")

savings.deposit(500)

savings.withdraw(50)

savings.withdraw(200)

savings.apply_interest()
