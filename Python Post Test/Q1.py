class BankAccount:
    __balance=1000
    def deposit(self, amount):
        self.__balance+=amount
    def withdraw(self,amount):
        if amount>self.__balance:
            print("Insufficient")
        else:
            self.__balance-=amount
    def get_balance(self):
        print(f"Current Balance : {self.__balance}")

a=BankAccount()
a.deposit(1000)
a.withdraw(200)
a.get_balance()

b=BankAccount()
b.deposit(500)
b.withdraw(100)
b.get_balance()
