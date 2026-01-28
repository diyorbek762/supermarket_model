class BankAccount:
    def __init__(self, name, initial_balance):
        self.name = name
        self.__balance = initial_balance
    
    def get_balance(self):
        return self.__balance
    
    def deposit(self, deposit_amount):
        if deposit_amount > 0:
            self.__balance += deposit_amount
            return f"{deposit_amount} deposited successfully!"
        else:
            return "Invalid deposit: Failed to deposit"
    def withdraw(self, withdraw_amount):
        if self.__balance >= withdraw_amount and withdraw_amount > 0:
            self.__balance -= withdraw_amount
            return f"{withdraw_amount} is withdrawned successfully!"
        elif not self.__balance >= withdraw_amount:
            return "Invalid withdraw amount!"
        elif withdraw_amount <= 0:
            return "Error!"

class SavingsAccount(BankAccount):
    def __init__(self, name, initial_balance, interest_rate):
        super().__init__(name, initial_balance)
        self.interest_rate = interest_rate
    def add_interest(self):
        interest_amount = self.get_balance() * self.interest_rate
        self.deposit(interest_amount)
        return "Added interest successfully!"
        

        

        
bank_account1 = BankAccount("Alice", 1000)
bank_account2 = SavingsAccount("Bob", 2000, 0.05)


print(bank_account2.interest_rate)
print(bank_account2.get_balance())
print(bank_account2.add_interest())
print(bank_account2.get_balance())

   