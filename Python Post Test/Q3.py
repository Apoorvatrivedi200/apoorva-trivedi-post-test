from abc import ABC, abstractmethod
class Payment:
    @abstractmethod
    def pay(self):
        pass
    def receipt(self):
        pass
    
class GPay(Payment):
    def pay(self):
        print("Payment Done!")
    def receipt(self):
        print("receipt generated!")
        
class CreditCard(Payment):
    def pay(self):
        print("Payment Done!")
    def receipt(self):
        print("receipt generated!")
        
g=GPay()
g.pay()
g.receipt()

c=CreditCard()
c.pay()
c.receipt()