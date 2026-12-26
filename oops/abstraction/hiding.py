from abc import ABC

class payment(ABC):
    def pay(self,amount):
        pass
    def print(self):
        print("payment success , recipt printed...")
        
class UPIPayments(payment):
    def pay(self ,amount):
        print("UPI payment done...",amount)
        super().print()
        

upi=UPIPayments()
upi.pay(500)
