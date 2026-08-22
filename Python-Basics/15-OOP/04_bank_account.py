"""
Problem 04: Bank Account

Difficulty: Easy-Medium

Create a class called BankAccount.

The class should accept:
- account_holder
- balance

The class should have two methods:
- deposit()
- withdraw()

The deposit() method should add the given amount to the account balance.

The withdraw() method should:
- Deduct the amount if sufficient balance is available.
- Print "Insufficient balance" if the withdrawal amount is greater than the balance.

Example:

account = BankAccount(account_holder="Ravi", balance=5000)

account.deposit(2000)
account.withdraw(1500)

Expected:

Ravi deposited 2000
Ravi withdrew 1500
Current balance: 5500

Requirements:

- Create a class called BankAccount.
- Use __init__ to initialize the account holder and balance.
- Store account_holder and balance as instance attributes.
- Create a deposit() method.
- Create a withdraw() method.
- Update the balance when money is deposited.
- Update the balance only when sufficient money is available for withdrawal.
- Display the account holder and current balance.
- Test both successful and unsuccessful withdrawals.

Concepts:

- Class
- Object
- __init__
- self
- Instance attributes
- Instance methods
- Parameters
- if/else
- Updating instance attributes
"""

class BankAccount:
    def __init__(self, account_holder, balance):
        self.account_holder = account_holder
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"New balance of {self.account_holder} is {self.balance}")

    def withdraw(self, amount):
        if self.balance >= amount:
            self.balance -= amount
            print(f"New balance of {self.account_holder} after withdrawal is {self.balance}")
        else:
            print(
                f"The account holder {self.account_holder} has insufficient balance: "
                f"{self.balance}"
            )


account1 = BankAccount("Ravi", 5000)

account1.deposit(2000)
account1.withdraw(3000)
account1.withdraw(5000)
account1.withdraw(1000)