class BankAccount:
    def __init__(self, new_account_no, starting_money):
        self.__account_number = 0
        self.__balance = 0.0

        self.set_account_number(new_account_no)
        self.set_balance(starting_money)

    def set_account_number(self, updated_number):
        if updated_number > 0:
            self.__account_number = updated_number
        else:
            print("Invalid account number.")

    def set_balance(self, new_amount):
        if new_amount >= 0:
            self.__balance = new_amount
        else:
            print("The balance must not be a negative number.")

    @property
    def account_number(self):
        return self.__account_number

    @property
    def balance(self):
        return self.__balance

school_savings = BankAccount(67420, 1000)

print("My Bank Account")
print("Account Number:", school_savings.account_number)
print("Balance: {:.2f}".format(school_savings.balance))

#Test if negative balance is allowed
print("\nTrying to change balance to -100")
school_savings.set_balance(-100)

print("Account Number:", school_savings.account_number)
print("Balance: {:.2f}".format(school_savings.balance))