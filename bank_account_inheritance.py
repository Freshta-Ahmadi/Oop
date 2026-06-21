
from datetime import datetime


class Account:
    def __init__(self, owner_id, account_number):
        self.owner_id = owner_id
        self.account_number = account_number
        self.balance = 0.0
        self.created_time = datetime.now()
        self.transaction = []

    def deposit(self, amount):
        self.balance += amount
        self.transaction.append({
            "amount": amount,
            "type": "deposit",
            "date": datetime.now().strftime("%B/%d/%Y"),
        })
        return self.balance

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            self.transaction.append({
                "amount": amount,
                "type": "withdraw",
                "date": datetime.now().strftime("%B/%d/%Y")
            })
            return self.balance
        else:
            return "not enough money"

    def show_balance(self):
        return self.balance


class SaveAccount(Account):
    def __init__(self, owner_id, account_number):
        super().__init__(owner_id, account_number)
        self.interest_rate = 0.02
        self.withdrawal_limit = 6

    def withdraw(self, amount):
        super().withdraw(amount)
        if len(self.transaction) > self.withdrawal_limit:
            return f"can't withdraw more than {self.withdrawal_limit} time in a months"

        else:
            return f"withdrew {len(self.transaction)} times in this month"

    def apply_interest(self):
        self.balance += self.balance * self.interest_rate
        return self.balance

    def get_account_type(self):
        return "Saving account"


class CheckAccount(Account):
    def __init__(self, owner_id, account_number):
        Account.__init__(self, owner_id, account_number)
        self.overdraft_limit = 500.0
        self.transaction_fee = 1.0

    def withdraw(self, amount):
        if self.overdraft_limit >= amount:
            new_balance = self.balance - amount
            if new_balance >= -self.overdraft_limit:
                self.balance = new_balance - (len(self.transaction) + self.transaction_fee)
                self.transaction.append({
                    "amount": amount,
                    "type": "withdraw",
                    "date": datetime.now().strftime("%B/%d/%Y")
                })
            else:
                print(f"can't withdraw more than {self.overdraft_limit}")
        else:
            print(f"you overdrawn {self.balance}")
            print(f"can't withdraw more than {self.overdraft_limit}")

    def get_account_type(self):
        return "Checking account"



c1 = Account("sds", "sdfC34")
c2 = CheckAccount("ali", "345dgfv")
c2.withdraw(100)
c2.withdraw(300)
c2.withdraw(600)
print(c2.transaction)
print(c2.show_balance())


ali = SaveAccount("ali",43563)
print(ali.deposit(5000))
print(ali.withdraw(456))
print(ali.withdraw(456))
print(ali.withdraw(456))
print(ali.withdraw(456))
print(ali.withdraw(456))
print(ali.withdraw(456))
print(ali.transaction)
print(ali.apply_interest())
# print(ali._count_monthly_withdrawal())
print(len(ali.transaction))

