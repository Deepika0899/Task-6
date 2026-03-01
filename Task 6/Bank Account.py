class BankAccount:
    def __init__(self, acc_no, balance):
        self.acc_no = acc_no
        self.__balance = balance

    def deposit(self, amt):
        self.__balance += amt

    def withdraw(self, amt):
        if amt <= self.__balance:
            self.__balance -= amt
        else:
            print("Insufficient balance")

    def get_balance(self):
        return self.__balance


class SavingsAccount(BankAccount):
    def __init__(self, acc_no, balance, rate):
        super().__init__(acc_no, balance)
        self.rate = rate

    def calculate_interest(self):
        return self.get_balance() * self.rate / 100


class CurrentAccount(BankAccount):
    def __init__(self, acc_no, balance, min_balance):
        super().__init__(acc_no, balance)
        self.min_balance = min_balance

    def withdraw(self, amt):
        if self.get_balance() - amt >= self.min_balance:
            super().withdraw(amt)
        else:
            print("Minimum balance required")